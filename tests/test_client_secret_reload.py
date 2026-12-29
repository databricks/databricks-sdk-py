import base64
import logging
import re
from urllib.parse import parse_qs

import pytest

from databricks.sdk import config as config_module
from databricks.sdk.config import Config
from databricks.sdk.oauth import ClientCredentials, _TokenRequestError, retrieve_token

_HOST = "https://workspace.cloud.databricks.com"
# Only an Azure host resolves an Azure environment, which the Azure token sources need.
_AZURE_HOST = "https://adb-123.azuredatabricks.net"
_DISCOVERY_URL = f"{_HOST}/oidc/.well-known/oauth-authorization-server"
_M2M_TOKEN_URL = f"{_HOST}/oidc/v1/token"
_TENANT_ID = "tenant-id"
_AAD_TOKEN_URL = f"https://login.microsoftonline.com/{_TENANT_ID}/oauth2/token"
_ARM_RESOURCE_ID = "/subscriptions/sub-id/resourceGroups/rg/providers/Microsoft.Databricks/workspaces/ws"
_CLIENT_ID = "client-id"
# expires_in 0 makes every authenticate() call refresh, so each test sees every token request.
_TOKEN = {"access_token": "token", "token_type": "Bearer", "expires_in": 0}
_REJECTED_SECRET = {
    "status_code": 401,
    "headers": {"Content-Type": "application/json"},
    "json": {"error": "invalid_client", "error_description": "Client authentication failed"},
}
_REJECTED_MESSAGE = ("invalid_client: Client authentication failed",)

_SECRET_ENV = {"oauth-m2m": "DATABRICKS_CLIENT_SECRET", "azure-client-secret": "ARM_CLIENT_SECRET"}
_IDENTITY_ENV = {
    "oauth-m2m": {"DATABRICKS_CLIENT_ID": _CLIENT_ID},
    "azure-client-secret": {"ARM_CLIENT_ID": _CLIENT_ID, "ARM_TENANT_ID": _TENANT_ID},
}
_PROFILE_FILE = {
    "oauth-m2m": "[p]\nclient_id = client-id\nclient_secret = {secret}\n",
    "azure-client-secret": "[p]\nazure_client_id = client-id\nazure_client_secret = {secret}\nazure_tenant_id = tenant-id\n",
}
_TOKEN_URL = {"oauth-m2m": _M2M_TOKEN_URL, "azure-client-secret": _AAD_TOKEN_URL}


@pytest.fixture(autouse=True)
def _oidc_discovery(requests_mock):
    requests_mock.get(
        _DISCOVERY_URL,
        json={"authorization_endpoint": f"{_HOST}/oidc/v1/authorize", "token_endpoint": _M2M_TOKEN_URL},
    )


def _credentials_sent(request):
    """Returns the (client_id, client_secret) a token request carries, from the Basic header or the form body."""
    auth = request.headers.get("Authorization", "")
    if auth.startswith("Basic "):
        client_id, secret = base64.b64decode(auth.removeprefix("Basic ")).decode("latin1").split(":", 1)
        return client_id, secret
    form = parse_qs(request.text)
    return form["client_id"][0], form["client_secret"][0]


def _token_requests(requests_mock):
    return [(r.url, *_credentials_sent(r)) for r in requests_mock.request_history if r.method == "POST"]


def _secrets_sent(requests_mock):
    return [secret for _, _, secret in _token_requests(requests_mock)]


def _token_endpoint(requests_mock, url, accepted):
    """Fake token endpoint. It issues a token only for a (client_id, secret) pair in `accepted`, so a revoked secret
    is rejected with invalid_client. Tests change `accepted` to model a rotation."""

    def respond(request, context):
        if _credentials_sent(request) in accepted:
            return dict(_TOKEN)
        context.status_code = 401
        context.headers["Content-Type"] = "application/json"
        return {"error": "invalid_client", "error_description": "Client authentication failed"}

    requests_mock.post(url, json=respond)


def _config_file(tmp_path):
    return tmp_path / "databrickscfg"


def _set_secret(monkeypatch, tmp_path, auth_type, source, secret):
    if source == "env":
        monkeypatch.setenv(_SECRET_ENV[auth_type], secret)
    else:
        _config_file(tmp_path).write_text(_PROFILE_FILE[auth_type].format(secret=secret))


def _make_config(monkeypatch, tmp_path, auth_type, source, secret="old", identity=None):
    for name, value in (identity or _IDENTITY_ENV[auth_type]).items():
        if source == "env":
            monkeypatch.setenv(name, value)
    _set_secret(monkeypatch, tmp_path, auth_type, source, secret)
    kwargs = {"host": _AZURE_HOST if auth_type == "azure-client-secret" else _HOST, "auth_type": auth_type}
    if auth_type == "oauth-m2m":
        kwargs["discovery_url"] = _DISCOVERY_URL
    if source == "file":
        kwargs.update(config_file=str(_config_file(tmp_path)), profile="p")
        if identity:
            # Identity keys in the profile are written from the given mapping, so tests can pin them.
            _config_file(tmp_path).write_text(
                "[p]\n"
                + "".join(f"{key} = {value}\n" for key, value in identity.items())
                + f"{_SECRET_KEY[auth_type]} = {secret}\n"
            )
    return Config(**kwargs)


_SECRET_KEY = {"oauth-m2m": "client_secret", "azure-client-secret": "azure_client_secret"}


@pytest.mark.parametrize(
    "auth_type,source,expected_headers,expected_secrets",
    [
        (
            "oauth-m2m",
            "env",
            {"Authorization": "Bearer token"},
            ["old", "new", "new"],
        ),
        (
            "oauth-m2m",
            "file",
            {"Authorization": "Bearer token"},
            ["old", "new", "new"],
        ),
        (
            "azure-client-secret",
            "env",
            {
                "Authorization": "Bearer token",
                "X-Databricks-Azure-SP-Management-Token": "token",
            },
            # The login and management token sources each recover on their own, and the second call reuses the new secret.
            ["old", "new", "old", "new", "new", "new"],
        ),
        (
            "azure-client-secret",
            "file",
            {
                "Authorization": "Bearer token",
                "X-Databricks-Azure-SP-Management-Token": "token",
            },
            ["old", "new", "old", "new", "new", "new"],
        ),
    ],
    ids=["oauth_m2m_env", "oauth_m2m_config_file", "azure_env", "azure_config_file"],
)
def test_rotated_client_secret_is_picked_up_from_its_source(
    requests_mock, monkeypatch, tmp_path, auth_type, source, expected_headers, expected_secrets
):
    accepted = {(_CLIENT_ID, "old")}
    _token_endpoint(requests_mock, _TOKEN_URL[auth_type], accepted)
    cfg = _make_config(monkeypatch, tmp_path, auth_type, source, "old")

    # The server revokes the old secret, and the new one replaces it in the same env var or profile.
    accepted.clear()
    accepted.add((_CLIENT_ID, "new"))
    _set_secret(monkeypatch, tmp_path, auth_type, source, "new")

    got = (cfg.authenticate(), cfg.authenticate(), _secrets_sent(requests_mock))
    assert got == (expected_headers, expected_headers, expected_secrets)


_UNAVAILABLE_CHANGES = {
    "env_unchanged": ("env", lambda m, p: None),
    "env_unset": ("env", lambda m, p: m.delenv("DATABRICKS_CLIENT_SECRET")),
    "env_empty": ("env", lambda m, p: m.setenv("DATABRICKS_CLIENT_SECRET", "")),
    "file_unchanged": ("file", lambda m, p: None),
    "file_missing": ("file", lambda m, p: _config_file(p).unlink()),
    "file_profile_missing": (
        "file",
        lambda m, p: _config_file(p).write_text("[other]\nclient_id = client-id\nclient_secret = new\n"),
    ),
    "file_key_missing": ("file", lambda m, p: _config_file(p).write_text("[p]\nclient_id = client-id\n")),
    "file_key_empty": (
        "file",
        lambda m, p: _config_file(p).write_text("[p]\nclient_id = client-id\nclient_secret =\n"),
    ),
    # \x81 is invalid in both UTF-8 and cp1252, so the read fails on any platform's default encoding.
    "file_not_decodable": (
        "file",
        lambda m, p: _config_file(p).write_bytes(b"[p]\nclient_id = client-id\nclient_secret = \x81\n"),
    ),
    "file_unparseable": (
        "file",
        lambda m, p: _config_file(p).write_text("[p]\nclient_id = client-id\nclient_secret = new\nnot a setting\n"),
    ),
}


@pytest.mark.parametrize("source,change", list(_UNAVAILABLE_CHANGES.values()), ids=list(_UNAVAILABLE_CHANGES.keys()))
def test_unavailable_source_raises_the_original_error_after_one_request(
    requests_mock, monkeypatch, tmp_path, source, change
):
    accepted = {(_CLIENT_ID, "new")}
    _token_endpoint(requests_mock, _M2M_TOKEN_URL, accepted)
    cfg = _make_config(monkeypatch, tmp_path, "oauth-m2m", source, "old")

    change(monkeypatch, tmp_path)

    with pytest.raises(_TokenRequestError) as raised:
        cfg.authenticate()
    got = (type(raised.value), raised.value.args, raised.value.status_code, _secrets_sent(requests_mock))
    assert got == (_TokenRequestError, _REJECTED_MESSAGE, 401, ["old"])


_NON_RETRYABLE_RESPONSES = {
    "invalid_grant": {
        "status_code": 400,
        "headers": {"Content-Type": "application/json"},
        "json": {"error": "invalid_grant", "error_description": "expired"},
    },
    "unauthorized_client": {
        "status_code": 401,
        "headers": {"Content-Type": "application/json"},
        "json": {"error": "unauthorized_client", "error_description": "not allowed"},
    },
    "error_code_without_oauth_error": {
        "status_code": 400,
        "headers": {"Content-Type": "application/json"},
        "json": {"errorCode": "INVALID_PARAMETER_VALUE", "message": "bad"},
    },
    "rate_limited": {
        "status_code": 429,
        "headers": {"Content-Type": "text/plain", "Retry-After": "5"},
        "content": b"slow down",
    },
    "server_error": {"status_code": 500, "headers": {"Content-Type": "text/plain"}, "content": b"internal"},
}


@pytest.mark.parametrize(
    "response,expected_args,expected_status,expected_error",
    [
        (
            _NON_RETRYABLE_RESPONSES["invalid_grant"],
            ("invalid_grant: expired",),
            400,
            "invalid_grant",
        ),
        (
            _NON_RETRYABLE_RESPONSES["unauthorized_client"],
            ("unauthorized_client: not allowed",),
            401,
            "unauthorized_client",
        ),
        (
            _NON_RETRYABLE_RESPONSES["error_code_without_oauth_error"],
            ("INVALID_PARAMETER_VALUE: unknown",),
            400,
            None,
        ),
        (_NON_RETRYABLE_RESPONSES["rate_limited"], (b"slow down",), 429, None),
        (_NON_RETRYABLE_RESPONSES["server_error"], (b"internal",), 500, None),
    ],
    ids=list(_NON_RETRYABLE_RESPONSES.keys()),
)
def test_errors_other_than_invalid_client_are_not_retried_or_reread(
    requests_mock, monkeypatch, mocker, tmp_path, response, expected_args, expected_status, expected_error
):
    requests_mock.post(_M2M_TOKEN_URL, **response)
    spy = mocker.spy(config_module, "_read_secret_from_source")
    cfg = _make_config(monkeypatch, tmp_path, "oauth-m2m", "env", "old")
    # A rotated value is available, so only the error decides whether it is used.
    monkeypatch.setenv("DATABRICKS_CLIENT_SECRET", "new")

    with pytest.raises(_TokenRequestError) as raised:
        cfg.authenticate()
    error = raised.value
    got = (type(error), error.args, error.status_code, error.error, _secrets_sent(requests_mock), spy.call_count)
    assert got == (_TokenRequestError, expected_args, expected_status, expected_error, ["old"], 0)


@pytest.mark.parametrize(
    "retry_responses,expected_status,expected_args",
    [
        # A rotated secret that is also rejected raises the second invalid_client error.
        (
            [_REJECTED_SECRET, _REJECTED_SECRET],
            401,
            _REJECTED_MESSAGE,
        ),
        # A transient failure on the retry raises that failure, not the first invalid_client.
        (
            [_REJECTED_SECRET, {"status_code": 503, "headers": {"Content-Type": "text/plain"}, "content": b"busy"}],
            503,
            (b"busy",),
        ),
    ],
    ids=["retry_rejected", "retry_unavailable"],
)
def test_failed_retry_raises_the_retry_error(
    requests_mock, monkeypatch, tmp_path, retry_responses, expected_status, expected_args
):
    requests_mock.post(_M2M_TOKEN_URL, retry_responses)
    cfg = _make_config(monkeypatch, tmp_path, "oauth-m2m", "env", "old")
    monkeypatch.setenv("DATABRICKS_CLIENT_SECRET", "new")

    with pytest.raises(_TokenRequestError) as raised:
        cfg.authenticate()
    got = (raised.value.status_code, raised.value.args, _secrets_sent(requests_mock))
    assert got == (expected_status, expected_args, ["old", "new"])


@pytest.mark.parametrize(
    "auth_type,before,after,expected_sent",
    [
        (
            "oauth-m2m",
            {"DATABRICKS_CLIENT_ID": "client-a"},
            {"DATABRICKS_CLIENT_ID": "client-b"},
            [(_M2M_TOKEN_URL, "client-a", "old"), (_M2M_TOKEN_URL, "client-a", "new")],
        ),
        (
            "azure-client-secret",
            {"ARM_CLIENT_ID": "client-a", "ARM_TENANT_ID": _TENANT_ID},
            {"ARM_CLIENT_ID": "client-b", "ARM_TENANT_ID": "other-tenant"},
            [
                (_AAD_TOKEN_URL, "client-a", "old"),
                (_AAD_TOKEN_URL, "client-a", "new"),
                (_AAD_TOKEN_URL, "client-a", "old"),
                (_AAD_TOKEN_URL, "client-a", "new"),
            ],
        ),
    ],
    ids=["oauth_m2m", "azure_client_secret"],
)
def test_client_id_and_token_url_are_not_reloaded(
    requests_mock, monkeypatch, tmp_path, auth_type, before, after, expected_sent
):
    # Only the old client ID and tenant are accepted, so a reloaded identity would fail the test.
    accepted = {("client-a", "old"), ("client-a", "new")}
    _token_endpoint(requests_mock, _TOKEN_URL[auth_type], accepted)
    if auth_type == "oauth-m2m":
        monkeypatch.setenv("DATABRICKS_CLIENT_ID", "client-a")
    cfg = _make_config(monkeypatch, tmp_path, auth_type, "env", "old", identity=before)

    accepted.clear()
    accepted.add(("client-a", "new"))
    for name, value in after.items():
        monkeypatch.setenv(name, value)
    monkeypatch.setenv(_SECRET_ENV[auth_type], "new")

    cfg.authenticate()
    assert _token_requests(requests_mock) == expected_sent


def test_constructor_secret_is_never_reloaded(requests_mock, monkeypatch, mocker):
    # The environment holds a different, working secret. The constructor value wins and must not be replaced by it.
    monkeypatch.setenv("DATABRICKS_CLIENT_SECRET", "new")
    _token_endpoint(requests_mock, _M2M_TOKEN_URL, {(_CLIENT_ID, "new")})
    spy = mocker.spy(config_module, "_read_secret_from_source")
    cfg = Config(
        host=_HOST, discovery_url=_DISCOVERY_URL, auth_type="oauth-m2m", client_id=_CLIENT_ID, client_secret="old"
    )

    with pytest.raises(_TokenRequestError) as raised:
        cfg.authenticate()
    got = (raised.value.status_code, raised.value.args, _secrets_sent(requests_mock), spy.call_count)
    assert got == (401, _REJECTED_MESSAGE, ["old"], 0)


@pytest.mark.parametrize("origin", ["constructor", "env"])
def test_direct_assignment_after_construction_does_not_change_the_provider(requests_mock, monkeypatch, origin):
    _token_endpoint(requests_mock, _M2M_TOKEN_URL, {(_CLIENT_ID, "old")})
    if origin == "env":
        monkeypatch.setenv("DATABRICKS_CLIENT_SECRET", "old")
        cfg = Config(host=_HOST, discovery_url=_DISCOVERY_URL, auth_type="oauth-m2m", client_id=_CLIENT_ID)
    else:
        cfg = Config(
            host=_HOST, discovery_url=_DISCOVERY_URL, auth_type="oauth-m2m", client_id=_CLIENT_ID, client_secret="old"
        )

    cfg.client_secret = "new"
    got = (cfg.authenticate(), _secrets_sent(requests_mock))
    assert got == ({"Authorization": "Bearer token"}, ["old"])


@pytest.mark.parametrize("source", ["env", "file"])
def test_programmatic_secret_after_init_auth_is_not_replaced_by_the_loaded_source(
    requests_mock, monkeypatch, mocker, tmp_path, source
):
    # The server accepts only the loaded value. Recovering from it would therefore mask the caller's explicit "X".
    _token_endpoint(requests_mock, _M2M_TOKEN_URL, {(_CLIENT_ID, "old")})
    cfg = _make_config(monkeypatch, tmp_path, "oauth-m2m", source, "old")
    spy = mocker.spy(config_module, "_read_secret_from_source")

    cfg.client_secret = "X"
    cfg.init_auth()
    with pytest.raises(_TokenRequestError) as raised:
        cfg.authenticate()
    got = (
        type(raised.value),
        raised.value.args,
        raised.value.status_code,
        _secrets_sent(requests_mock),
        cfg._secret_reader("client_secret") is None,
        spy.call_count,
    )
    assert got == (_TokenRequestError, _REJECTED_MESSAGE, 401, ["X"], True, 0)


def test_relative_config_file_is_reread_from_the_file_that_was_loaded(requests_mock, monkeypatch, tmp_path):
    load_dir = tmp_path / "load"
    other_dir = tmp_path / "other"
    load_dir.mkdir()
    other_dir.mkdir()
    (load_dir / "databrickscfg").write_text(_PROFILE_FILE["oauth-m2m"].format(secret="old"))
    # A file with the same name in another directory holds a secret the server rejects, so reading it would fail.
    (other_dir / "databrickscfg").write_text(_PROFILE_FILE["oauth-m2m"].format(secret="decoy"))
    accepted = {(_CLIENT_ID, "old")}
    _token_endpoint(requests_mock, _M2M_TOKEN_URL, accepted)

    monkeypatch.chdir(load_dir)
    cfg = Config(
        host=_HOST,
        discovery_url=_DISCOVERY_URL,
        auth_type="oauth-m2m",
        config_file="databrickscfg",
        profile="p",
    )
    accepted.clear()
    accepted.add((_CLIENT_ID, "new"))
    (load_dir / "databrickscfg").write_text(_PROFILE_FILE["oauth-m2m"].format(secret="new"))

    monkeypatch.chdir(other_dir)
    got = (cfg.authenticate(), _secrets_sent(requests_mock))
    assert got == ({"Authorization": "Bearer token"}, ["old", "new"])


def test_malformed_config_file_on_reload_logs_no_secret_content(requests_mock, monkeypatch, tmp_path, caplog):
    accepted = {(_CLIENT_ID, "old")}
    _token_endpoint(requests_mock, _M2M_TOKEN_URL, accepted)
    cfg = _make_config(monkeypatch, tmp_path, "oauth-m2m", "file", "old")

    accepted.clear()
    accepted.add((_CLIENT_ID, "fresh"))
    # The raw line holds a secret-looking token, which configparser would quote in its error message.
    _config_file(tmp_path).write_text(
        "[p]\nclient_id = client-id\nclient_secret = s3cr3t-FRESH\nthis line has s3cr3t-LINE but no delimiter\n"
    )

    caplog.clear()
    with caplog.at_level(logging.DEBUG, logger="databricks.sdk"):
        with pytest.raises(_TokenRequestError) as raised:
            cfg.authenticate()
    got = (
        type(raised.value),
        raised.value.status_code,
        "Could not re-read client_secret" in caplog.text,
        "s3cr3t" in caplog.text,
        "no delimiter" in caplog.text,
    )
    assert got == (_TokenRequestError, 401, True, False, False)


def test_arm_discovery_token_recovers_after_rotation(requests_mock, monkeypatch):
    monkeypatch.setenv("ARM_CLIENT_ID", _CLIENT_ID)
    monkeypatch.setenv("ARM_TENANT_ID", _TENANT_ID)
    monkeypatch.setenv("ARM_CLIENT_SECRET", "old")
    accepted = {(_CLIENT_ID, "new")}
    rotated = []

    def respond(request, context):
        if not rotated:
            # The rotation lands while Config is discovering the workspace host with the ARM token.
            rotated.append(True)
            monkeypatch.setenv("ARM_CLIENT_SECRET", "new")
        if _credentials_sent(request) in accepted:
            return dict(_TOKEN)
        context.status_code = 401
        context.headers["Content-Type"] = "application/json"
        return {"error": "invalid_client", "error_description": "Client authentication failed"}

    requests_mock.post(_AAD_TOKEN_URL, json=respond)
    # The SDK joins the ARM endpoint, which ends in a slash, with the resource ID, so the path may have two slashes.
    requests_mock.get(
        re.compile(r"https://management\.azure\.com/+subscriptions/.*api-version=2018-04-01"),
        json={"properties": {"workspaceUrl": "adb-123.azuredatabricks.net"}},
    )

    cfg = Config(azure_workspace_resource_id=_ARM_RESOURCE_ID, auth_type="azure-client-secret")
    got = (cfg.host, cfg.authenticate(), _secrets_sent(requests_mock))
    assert got == (
        "https://adb-123.azuredatabricks.net",
        {
            "Authorization": "Bearer token",
            "X-Databricks-Azure-Workspace-Resource-Id": _ARM_RESOURCE_ID,
            "X-Databricks-Azure-SP-Management-Token": "token",
        },
        ["old", "new", "old", "new", "old", "new"],
    )


def test_overlapping_refresh_does_not_roll_back_a_newer_secret(requests_mock):
    # Rejected: S1. Accepted: S2 and S3. The nested refresh below installs S3 while the outer one still holds S2.
    _token_endpoint(requests_mock, _M2M_TOKEN_URL, {(_CLIENT_ID, "S2"), (_CLIENT_ID, "S3")})
    reads = []
    source = None

    def reader():
        reads.append(None)
        if len(reads) == 1:
            source.refresh()
            return "S2"
        return "S3"

    source = ClientCredentials(
        client_id=_CLIENT_ID,
        client_secret="S1",
        token_url=_M2M_TOKEN_URL,
        use_header=True,
        _client_secret_reader=reader,
    )
    source.refresh()

    got = (source.client_secret, _secrets_sent(requests_mock))
    assert got == ("S3", ["S1", "S1", "S3", "S2"])


_DEEPLY_NESTED_BODY = b"[" * 100_000 + b"]" * 100_000


@pytest.mark.parametrize(
    "status_code,retryable_status_codes",
    [(503, (503,)), (429, (429,))],
    ids=["unavailable", "rate_limited"],
)
def test_deeply_nested_error_body_keeps_the_status_for_retries(requests_mock, status_code, retryable_status_codes):
    # json parsing of this body exhausts the recursion limit, which is not a ValueError.
    requests_mock.post(
        _M2M_TOKEN_URL,
        status_code=status_code,
        headers={"Content-Type": "application/json"},
        content=_DEEPLY_NESTED_BODY,
    )

    with pytest.raises(_TokenRequestError) as raised:
        retrieve_token(_CLIENT_ID, "secret", _M2M_TOKEN_URL, {}, _retryable_status_codes=retryable_status_codes)
    error = raised.value
    got = (type(error), error.status_code, error.error, error.args)
    assert got == (_TokenRequestError, status_code, None, (_DEEPLY_NESTED_BODY,))


def _overlapping_replacement_is_used(requests_mock, reader, accepted):
    """Runs a refresh whose secret S1 is rejected, while another refresh installs S2 in the meantime."""
    installed = []
    source = None

    def respond(request, context):
        secret = _credentials_sent(request)[1]
        if secret == "S1" and not installed:
            installed.append(True)
            # Stands in for an overlapping refresh that finished while this S1 request was in flight.
            source._replace_client_secret("S1", "S2")
        if secret in accepted:
            return dict(_TOKEN)
        context.status_code = 401
        context.headers["Content-Type"] = "application/json"
        return {"error": "invalid_client", "error_description": "Client authentication failed"}

    requests_mock.post(_M2M_TOKEN_URL, json=respond)
    source = ClientCredentials(
        client_id=_CLIENT_ID,
        client_secret="S1",
        token_url=_M2M_TOKEN_URL,
        use_header=True,
        _client_secret_reader=reader,
    )
    try:
        source.refresh()
        outcome = "ok"
    except _TokenRequestError as e:
        outcome = ("raised", e.status_code, e.error)
    return (outcome, source.client_secret, _secrets_sent(requests_mock))


@pytest.mark.parametrize(
    "reader,accepted,expected",
    [
        # Without a source the installed S2 is used.
        (None, {"S2"}, ("ok", "S2", ["S1", "S2"])),
        # A source that still holds the rejected S1 does not hide the installed S2.
        (lambda: "S1", {"S2"}, ("ok", "S2", ["S1", "S2"])),
        # If the installed S2 is also rejected, the retry error is raised after one retry.
        (None, {"S3"}, (("raised", 401, "invalid_client"), "S2", ["S1", "S2"])),
    ],
    ids=["no_source", "source_still_rejected", "installed_secret_rejected"],
)
def test_overlapping_refresh_uses_a_secret_installed_meanwhile(requests_mock, reader, accepted, expected):
    got = _overlapping_replacement_is_used(requests_mock, reader, accepted)
    assert got == expected


class _ConfigWithoutSecretReader:
    """A duck-typed config written before secret reloading: it forwards everything to a Config except _secret_reader."""

    def __init__(self, cfg):
        self._cfg = cfg

    def __getattr__(self, name):
        if name == "_secret_reader":
            raise AttributeError(name)
        return getattr(self._cfg, name)


@pytest.mark.parametrize(
    "rotate,expected",
    [
        (False, ({"Authorization": "Bearer token"}, ["old"])),
        # Without a reader, a rejected secret is final, as it was before secret reloading.
        (True, ((401, _REJECTED_MESSAGE), ["old"])),
    ],
)
def test_config_without_secret_reader_keeps_the_fixed_secret(requests_mock, monkeypatch, rotate, expected):
    from databricks.sdk.credentials_provider import oauth_service_principal

    monkeypatch.setenv("DATABRICKS_CLIENT_SECRET", "old")
    cfg = Config(host=_HOST, discovery_url=_DISCOVERY_URL, auth_type="oauth-m2m", client_id=_CLIENT_ID)
    provider = oauth_service_principal(_ConfigWithoutSecretReader(cfg))
    if rotate:
        monkeypatch.setenv("DATABRICKS_CLIENT_SECRET", "new")
    _token_endpoint(requests_mock, _M2M_TOKEN_URL, {(_CLIENT_ID, "new" if rotate else "old")})

    try:
        result = provider()
    except _TokenRequestError as e:
        result = (e.status_code, e.args)
    assert (result, _secrets_sent(requests_mock)) == expected
