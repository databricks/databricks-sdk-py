import copy
import pathlib
from urllib.parse import parse_qs, urlparse

import pytest
import requests

from databricks.sdk._base_client import _BaseClient
from databricks.sdk.config import Config
from databricks.sdk.core import ApiClient
from databricks.sdk.credentials_provider import OAuthCredentialsProvider, OauthCredentialsStrategy
from databricks.sdk.oauth import (
    ClientCredentials,
    HostMetadata,
    OAuthClient,
    OidcEndpoints,
    PATOAuthTokenExchange,
    Token,
    TokenCache,
    _TokenRequestError,
    get_account_endpoints,
    get_endpoints_from_url,
    get_host_metadata,
    get_workspace_endpoints,
    retrieve_token,
)

from .clock import FakeClock


def test_token_cache_unique_filename_by_host():
    common_args = dict(
        client_id="abc",
        redirect_url="http://localhost:8020",
        oidc_endpoints=OidcEndpoints("http://localhost:1234", "http://localhost:1234"),
    )
    assert (
        TokenCache(host="http://localhost:", **common_args).filename
        != TokenCache("https://bar.cloud.databricks.com", **common_args).filename
    )


def test_token_cache_unique_filename_by_client_id():
    common_args = dict(
        host="http://localhost:",
        redirect_url="http://localhost:8020",
        oidc_endpoints=OidcEndpoints("http://localhost:1234", "http://localhost:1234"),
    )
    assert TokenCache(client_id="abc", **common_args).filename != TokenCache(client_id="def", **common_args).filename


def test_token_cache_unique_filename_by_scopes():
    common_args = dict(
        host="http://localhost:",
        client_id="abc",
        redirect_url="http://localhost:8020",
        oidc_endpoints=OidcEndpoints("http://localhost:1234", "http://localhost:1234"),
    )
    assert TokenCache(scopes=["foo"], **common_args).filename != TokenCache(scopes=["bar"], **common_args).filename


def test_token_cache_unique_filename_by_profile():
    common_args = dict(
        host="http://localhost:",
        client_id="abc",
        redirect_url="http://localhost:8020",
        oidc_endpoints=OidcEndpoints("http://localhost:1234", "http://localhost:1234"),
    )
    assert TokenCache(profile="dev", **common_args).filename != TokenCache(profile="prod", **common_args).filename


def test_token_cache_filename_no_profile_matches_empty_profile():
    common_args = dict(
        host="http://localhost:",
        client_id="abc",
        redirect_url="http://localhost:8020",
        oidc_endpoints=OidcEndpoints("http://localhost:1234", "http://localhost:1234"),
    )
    assert TokenCache(**common_args).filename == TokenCache(profile=None, **common_args).filename


def test_token_cache_filename_no_delimiter_collision():
    """Scopes and profile with shared comma content must not collide."""
    common_args = dict(
        host="http://localhost:",
        client_id="abc",
        redirect_url="http://localhost:8020",
        oidc_endpoints=OidcEndpoints("http://localhost:1234", "http://localhost:1234"),
    )
    assert (
        TokenCache(scopes=["a,b"], profile="c", **common_args).filename
        != TokenCache(scopes=["a"], profile=",bc", **common_args).filename
    )


def test_token_cache_group_isolation_preserves_normal_cache_key():
    """Verifies grouped caches are distinct without changing the legacy normal cache key."""
    common_args = dict(
        host="http://localhost:",
        client_id="abc",
        oidc_endpoints=OidcEndpoints("http://localhost:1234", "http://localhost:1234"),
    )
    normal = TokenCache(**common_args).filename

    # Changing this hash would orphan existing ungrouped credentials on disk.
    assert pathlib.Path(normal).name == "676cce09b3b66924475b6ad807598b3550b6731a3debca900d42ed88f462e366.json"
    assert TokenCache(group_id=None, **common_args).filename == normal
    assert TokenCache(group_id="group-a", **common_args).filename != normal
    assert (
        TokenCache(group_id="group-a", **common_args).filename != TokenCache(group_id="group-b", **common_args).filename
    )


@pytest.mark.parametrize(
    "authorization_endpoint",
    [
        "https://workspace.cloud.databricks.com/oidc/v1/authorize",
        "https://accounts.cloud.databricks.com/oidc/accounts/account-id/v1/authorize",
        "https://db.cloud.databricks.com/oidc/accounts/account-id/v1/authorize",
    ],
    ids=["workspace", "account", "unified"],
)
def test_oauth_client_adds_group_to_authorization_only(requests_mock, authorization_endpoint):
    """Verifies browser OAuth sends assume_group only on the authorization request."""
    token_endpoint = authorization_endpoint.replace("authorize", "token")
    requests_mock.post(
        token_endpoint,
        json={"access_token": "token", "token_type": "Bearer", "expires_in": 3600},
    )
    oauth_client = OAuthClient(
        OidcEndpoints(authorization_endpoint, token_endpoint),
        "http://localhost:8020",
        "client-id",
        group_id="group-id",
    )

    consent = oauth_client.initiate_consent()
    authorization_query = parse_qs(urlparse(consent.authorization_url).query)
    assert authorization_query["assume_group"] == ["group-id"]

    consent.exchange("code", consent._state)
    token_form = parse_qs(requests_mock.last_request.text, keep_blank_values=True)
    assert "assume_group" not in token_form


def test_grouped_oauth_session_refresh_omits_group(requests_mock):
    """Verifies a grouped browser session refreshes without resending assume_group."""
    token_endpoint = "https://workspace.cloud.databricks.com/oidc/v1/token"
    token_responses = iter(
        [
            {
                "access_token": "expired-role-token",
                "refresh_token": "role-refresh-token",
                "token_type": "Bearer",
                "expires_in": -1,
            },
            {"access_token": "refreshed-role-token", "token_type": "Bearer", "expires_in": 3600},
        ]
    )
    token_request = requests_mock.post(
        token_endpoint,
        json=lambda _request, _context: next(token_responses),
    )
    oauth_client = OAuthClient(
        OidcEndpoints("https://workspace.cloud.databricks.com/oidc/v1/authorize", token_endpoint),
        "http://localhost:8020",
        "client-id",
        group_id="group-id",
    )

    consent = oauth_client.initiate_consent()
    credentials = consent.exchange("code", consent._state)
    token = credentials.token()

    assert token.access_token == "refreshed-role-token"
    assert token_request.call_count == 2
    authorization_code_form = parse_qs(token_request.request_history[0].text, keep_blank_values=True)
    refresh_form = parse_qs(token_request.request_history[1].text, keep_blank_values=True)
    assert "assume_group" not in authorization_code_form
    assert refresh_form["grant_type"] == ["refresh_token"]
    assert refresh_form["refresh_token"] == ["role-refresh-token"]
    assert "assume_group" not in refresh_form


def test_pat_oauth_exchange_sends_group_in_token_form(requests_mock):
    """Verifies PAT-to-OAuth exchange includes the requested group in its token form."""
    requests_mock.post(
        "https://workspace.cloud.databricks.com/oidc/v1/token",
        json={"access_token": "token", "token_type": "Bearer", "expires_in": 3600},
    )
    source = PATOAuthTokenExchange(
        get_original_token=lambda: "pat",
        host="https://workspace.cloud.databricks.com",
        scopes="all-apis",
        group_id="group-id",
    )

    source.token()

    token_form = parse_qs(requests_mock.last_request.text)
    assert token_form["assume_group"] == ["group-id"]


def test_account_oidc_endpoints(requests_mock):
    requests_mock.get(
        "https://accounts.cloud.databricks.com/oidc/accounts/abc-123/.well-known/oauth-authorization-server",
        json={
            "authorization_endpoint": "https://accounts.cloud.databricks.com/oidc/accounts/abc-123/oauth/authorize",
            "token_endpoint": "https://accounts.cloud.databricks.com/oidc/accounts/abc-123/oauth/token",
        },
    )
    client = _BaseClient(clock=FakeClock())
    endpoints = get_account_endpoints("accounts.cloud.databricks.com", "abc-123", client=client)
    assert endpoints == OidcEndpoints(
        "https://accounts.cloud.databricks.com/oidc/accounts/abc-123/oauth/authorize",
        "https://accounts.cloud.databricks.com/oidc/accounts/abc-123/oauth/token",
    )


def test_account_oidc_endpoints_retry_on_429(requests_mock):
    # It doesn't seem possible to use requests_mock to return different responses for the same request, e.g. when
    # simulating a transient failure. Instead, the nth_request matcher increments a test-wide counter and only matches
    # the nth request.
    request_count = 0

    def nth_request(n):
        def observe_request(_request):
            nonlocal request_count
            is_match = request_count == n
            if is_match:
                request_count += 1
            return is_match

        return observe_request

    requests_mock.get(
        "https://accounts.cloud.databricks.com/oidc/accounts/abc-123/.well-known/oauth-authorization-server",
        additional_matcher=nth_request(0),
        status_code=429,
    )
    requests_mock.get(
        "https://accounts.cloud.databricks.com/oidc/accounts/abc-123/.well-known/oauth-authorization-server",
        additional_matcher=nth_request(1),
        json={
            "authorization_endpoint": "https://accounts.cloud.databricks.com/oidc/accounts/abc-123/oauth/authorize",
            "token_endpoint": "https://accounts.cloud.databricks.com/oidc/accounts/abc-123/oauth/token",
        },
    )
    client = _BaseClient(clock=FakeClock())
    endpoints = get_account_endpoints("accounts.cloud.databricks.com", "abc-123", client=client)
    assert endpoints == OidcEndpoints(
        "https://accounts.cloud.databricks.com/oidc/accounts/abc-123/oauth/authorize",
        "https://accounts.cloud.databricks.com/oidc/accounts/abc-123/oauth/token",
    )


def test_workspace_oidc_endpoints(requests_mock):
    requests_mock.get(
        "https://my-workspace.cloud.databricks.com/oidc/.well-known/oauth-authorization-server",
        json={
            "authorization_endpoint": "https://my-workspace.cloud.databricks.com/oidc/oauth/authorize",
            "token_endpoint": "https://my-workspace.cloud.databricks.com/oidc/oauth/token",
        },
    )
    client = _BaseClient(clock=FakeClock())
    endpoints = get_workspace_endpoints("my-workspace.cloud.databricks.com", client=client)
    assert endpoints == OidcEndpoints(
        "https://my-workspace.cloud.databricks.com/oidc/oauth/authorize",
        "https://my-workspace.cloud.databricks.com/oidc/oauth/token",
    )


def test_workspace_oidc_endpoints_retry_on_429(requests_mock):
    request_count = 0

    def nth_request(n):
        def observe_request(_request):
            nonlocal request_count
            is_match = request_count == n
            if is_match:
                request_count += 1
            return is_match

        return observe_request

    requests_mock.get(
        "https://my-workspace.cloud.databricks.com/oidc/.well-known/oauth-authorization-server",
        additional_matcher=nth_request(0),
        status_code=429,
    )
    requests_mock.get(
        "https://my-workspace.cloud.databricks.com/oidc/.well-known/oauth-authorization-server",
        additional_matcher=nth_request(1),
        json={
            "authorization_endpoint": "https://my-workspace.cloud.databricks.com/oidc/oauth/authorize",
            "token_endpoint": "https://my-workspace.cloud.databricks.com/oidc/oauth/token",
        },
    )
    client = _BaseClient(clock=FakeClock())
    endpoints = get_workspace_endpoints("my-workspace.cloud.databricks.com", client=client)
    assert endpoints == OidcEndpoints(
        "https://my-workspace.cloud.databricks.com/oidc/oauth/authorize",
        "https://my-workspace.cloud.databricks.com/oidc/oauth/token",
    )


_DUMMY_HOST = "https://dummy-workspace.databricks.com"
_DUMMY_ACCOUNT_HOST = "https://dummy-accounts.databricks.com"
_DUMMY_ACCOUNT_ID = "00000000-0000-0000-0000-000000000001"
_DUMMY_WORKSPACE_ID = "111111111111111"


@pytest.mark.parametrize(
    "host,response_json,expected",
    [
        pytest.param(
            _DUMMY_HOST,
            {
                "oidc_endpoint": f"{_DUMMY_HOST}/oidc",
                "account_id": _DUMMY_ACCOUNT_ID,
                "workspace_id": _DUMMY_WORKSPACE_ID,
            },
            HostMetadata(
                oidc_endpoint=f"{_DUMMY_HOST}/oidc", account_id=_DUMMY_ACCOUNT_ID, workspace_id=_DUMMY_WORKSPACE_ID
            ),
            id="workspace-static-oidc-endpoint",
        ),
        pytest.param(
            _DUMMY_ACCOUNT_HOST,
            {"oidc_endpoint": f"{_DUMMY_ACCOUNT_HOST}/oidc/accounts/{{account_id}}"},
            HostMetadata(
                oidc_endpoint=f"{_DUMMY_ACCOUNT_HOST}/oidc/accounts/{{account_id}}", account_id=None, workspace_id=None
            ),
            id="account-raw-oidc-endpoint-template",
        ),
    ],
)
def test_get_host_metadata(requests_mock, host, response_json, expected):
    requests_mock.get(f"{host}/.well-known/databricks-config", json=response_json)
    client = _BaseClient(clock=FakeClock())
    assert get_host_metadata(host, client=client) == expected


def test_get_host_metadata_raises_on_http_error(requests_mock):
    requests_mock.get(f"{_DUMMY_HOST}/.well-known/databricks-config", status_code=404, json={"error": "not found"})
    client = _BaseClient(clock=FakeClock())
    with pytest.raises(ValueError, match="Failed to fetch host metadata"):
        get_host_metadata(_DUMMY_HOST, client=client)


def test_get_endpoints_from_url(requests_mock):
    requests_mock.get(
        f"{_DUMMY_HOST}/oidc",
        json={
            "authorization_endpoint": f"{_DUMMY_HOST}/oidc/v1/authorize",
            "token_endpoint": f"{_DUMMY_HOST}/oidc/v1/token",
        },
    )
    client = _BaseClient(clock=FakeClock())
    endpoints = get_endpoints_from_url(f"{_DUMMY_HOST}/oidc", client=client)
    assert endpoints == OidcEndpoints(
        authorization_endpoint=f"{_DUMMY_HOST}/oidc/v1/authorize",
        token_endpoint=f"{_DUMMY_HOST}/oidc/v1/token",
    )


def test_oauth_client_from_host(requests_mock, monkeypatch):
    # from_host imports Config and credentials_strategy only when called, so only a call checks those imports.
    discovery_url = f"{_DUMMY_HOST}/oidc/.well-known/oauth-authorization-server"
    monkeypatch.setenv("DATABRICKS_DISCOVERY_URL", discovery_url)
    requests_mock.get(
        discovery_url,
        json={
            "authorization_endpoint": f"{_DUMMY_HOST}/oidc/v1/authorize",
            "token_endpoint": f"{_DUMMY_HOST}/oidc/v1/token",
        },
    )

    oauth_client = OAuthClient.from_host(_DUMMY_HOST, "client-id", "http://localhost:8020")

    authorization_url = oauth_client.initiate_consent().authorization_url
    assert authorization_url.startswith(f"{_DUMMY_HOST}/oidc/v1/authorize?")
    assert parse_qs(urlparse(authorization_url).query)["client_id"] == ["client-id"]


_WORKSPACE_HOST = "https://workspace.cloud.databricks.com"
_TOKEN_URL = f"{_WORKSPACE_HOST}/oidc/v1/token"


def _api_client(http_timeout_seconds):
    control_plane_token = Token(access_token="control-plane-token", token_type="Bearer")
    credentials_strategy = OauthCredentialsStrategy(
        "fixture-oauth",
        lambda _: OAuthCredentialsProvider(
            lambda: {"Authorization": "Bearer control-plane-token"}, lambda: control_plane_token
        ),
    )
    return ApiClient(
        Config(
            host=_WORKSPACE_HOST, credentials_strategy=credentials_strategy, http_timeout_seconds=http_timeout_seconds
        )
    )


# Each lambda starts one token request with the given timeout setting.
_TOKEN_REQUESTS = {
    "client_credentials": lambda timeout: ClientCredentials(
        client_id="client-id", client_secret="secret", token_url=_TOKEN_URL, http_timeout_seconds=timeout
    ).refresh(),
    "pat_exchange": lambda timeout: PATOAuthTokenExchange(
        get_original_token=lambda: "pat", host=_WORKSPACE_HOST, scopes="all-apis", http_timeout_seconds=timeout
    ).refresh(),
    "api_client_get_oauth_token": lambda timeout: _api_client(timeout).get_oauth_token("authDetails"),
}


@pytest.mark.parametrize("request_token", _TOKEN_REQUESTS.values(), ids=_TOKEN_REQUESTS.keys())
@pytest.mark.parametrize(
    "http_timeout_seconds,want_timeout",
    [(None, 60), (7, 60), (60, 60), (120, 120)],
    ids=["unset", "below_minimum", "minimum", "above_minimum"],
)
def test_token_request_timeout_is_http_timeout_seconds_with_minimum(
    requests_mock, request_token, http_timeout_seconds, want_timeout
):
    requests_mock.post(_TOKEN_URL, json={"access_token": "token", "token_type": "Bearer", "expires_in": 3600})

    request_token(http_timeout_seconds)

    assert requests_mock.last_request.timeout == want_timeout


@pytest.mark.parametrize("timeout,want_timeout", [(None, 60), (7, 7)], ids=["unset", "given"])
def test_retrieve_token_timeout(requests_mock, timeout, want_timeout):
    # The minimum applies to Config.http_timeout_seconds, so a caller can still pass a shorter timeout here.
    requests_mock.post(_TOKEN_URL, json={"access_token": "token", "token_type": "Bearer", "expires_in": 3600})

    retrieve_token("client-id", "", _TOKEN_URL, {}, timeout=timeout)

    assert requests_mock.last_request.timeout == want_timeout


# Without retryable statuses, each row raises the error and args it raised before, except that a ValueError is now its
# subclass _TokenRequestError.
@pytest.mark.parametrize(
    "response,retryable_status_codes,expected",
    [
        (
            {
                "status_code": 400,
                "headers": {"Content-Type": "application/json"},
                "json": {"error": "invalid_client", "error_description": "bad\r\nsecret"},
            },
            (),
            (_TokenRequestError, ("invalid_client: bad secret",), 400, None),
        ),
        (
            {"status_code": 502, "headers": {"Content-Type": "text/html"}, "content": b"<html>busy</html>"},
            (),
            (_TokenRequestError, (b"<html>busy</html>",), 502, None),
        ),
        (
            {"status_code": 429, "headers": {"Content-Type": "text/plain", "Retry-After": "5"}, "content": b"slow"},
            (),
            (_TokenRequestError, (b"slow",), 429, "5"),
        ),
        ({"status_code": 503, "content": b"<html>busy</html>"}, (), (KeyError, ("content-type",), None, None)),
        (
            {"status_code": 503, "headers": {"Content-Type": "application/json"}, "content": b"<html>busy</html>"},
            (),
            (requests.exceptions.JSONDecodeError, ("Expecting value: line 1 column 1 (char 0)",), None, None),
        ),
        (
            {"status_code": 400, "headers": {"Content-Type": "application/json"}, "json": ["e"]},
            (),
            (AttributeError, ("'list' object has no attribute 'get'",), None, None),
        ),
        (
            {
                "status_code": 400,
                "headers": {"Content-Type": "application/json"},
                "json": {"error": "e", "error_description": 5},
            },
            (),
            (AttributeError, ("'int' object has no attribute 'replace'",), None, None),
        ),
        # A body that cannot be parsed is a 400, so it raises as before even for a caller that retries 503.
        ({"status_code": 400, "content": b"<html>busy</html>"}, (503,), (KeyError, ("content-type",), None, None)),
        # A caller that retries 503 gets the status and the raw body, whatever the body is.
        (
            {"status_code": 503, "content": b"<html>busy</html>"},
            (503,),
            (_TokenRequestError, (b"<html>busy</html>",), 503, None),
        ),
        (
            {"status_code": 503, "headers": {"Content-Type": "application/json"}, "content": b"<html>busy</html>"},
            (503,),
            (_TokenRequestError, (b"<html>busy</html>",), 503, None),
        ),
    ],
    ids=[
        "json_error",
        "body_is_text",
        "retry_after",
        "no_content_type",
        "invalid_json",
        "json_not_an_object",
        "summary_not_a_string",
        "unparseable_body_not_retryable_status",
        "no_content_type_retryable_status",
        "invalid_json_retryable_status",
    ],
)
def test_retrieve_token_error(requests_mock, response, retryable_status_codes, expected):
    requests_mock.post(_TOKEN_URL, **response)

    with pytest.raises(Exception) as raised:
        retrieve_token("client-id", "", _TOKEN_URL, {}, _retryable_status_codes=retryable_status_codes)

    error = raised.value
    got = (type(error), error.args, getattr(error, "status_code", None), getattr(error, "retry_after", None))
    assert got == expected


# copy and deepcopy rebuild the error through the same __reduce_ex__ protocol as pickle.
@pytest.mark.parametrize("clone", [copy.copy, copy.deepcopy], ids=["copy", "deepcopy"])
def test_token_request_error_can_be_copied(clone):
    error = _TokenRequestError("slow_down: busy", 429, "5")

    cloned = clone(error)

    assert (type(cloned), cloned.args, cloned.status_code, cloned.retry_after) == (
        _TokenRequestError,
        ("slow_down: busy",),
        429,
        "5",
    )
