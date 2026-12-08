import base64
import json
import os
import pathlib
import platform
import random
import ssl
import string
from datetime import datetime
from http.server import BaseHTTPRequestHandler

import pytest

from databricks.sdk import WorkspaceClient, errors, useragent
from databricks.sdk.core import ApiClient, Config, DatabricksError
from databricks.sdk.credentials_provider import (
    CliTokenSource,
    CredentialsProvider,
    CredentialsStrategy,
    DatabricksCliTokenSource,
    databricks_cli,
)
from databricks.sdk.environments import ENVIRONMENTS, AzureEnvironment, Cloud, DatabricksEnvironment
from databricks.sdk.oauth import Token
from databricks.sdk.service.catalog import PermissionsChange
from databricks.sdk.service.iam import AccessControlRequest
from databricks.sdk.version import __version__

from .conftest import noop_credentials
from .fixture_server import http_fixture_server


def test_parse_dsn():
    cfg = Config.parse_dsn("databricks://user:pass@foo.databricks.com?retry_timeout_seconds=600")

    headers = cfg.authenticate()

    assert headers["Authorization"] == "Basic dXNlcjpwYXNz"
    assert "basic" == cfg.auth_type


def test_group_id_does_not_change_api_request_headers(requests_mock):
    """Verifies role selection changes authentication without adding API request headers."""
    requests_mock.get("/test", json={})

    normal_config = Config(host="http://localhost", credentials_strategy=noop_credentials)
    ApiClient(normal_config).do("GET", "/test")
    normal_headers = dict(requests_mock.last_request.headers)

    grouped_config = Config(host="http://localhost", group_id="group-id", credentials_strategy=noop_credentials)
    ApiClient(grouped_config).do("GET", "/test")
    grouped_headers = dict(requests_mock.last_request.headers)

    assert grouped_headers == normal_headers


def test_databricks_cli_token_source_relative_path(config):
    config.databricks_cli_path = "./relative/path/to/cli"
    ts = DatabricksCliTokenSource(config)
    assert ts._cmd[0] == config.databricks_cli_path


def test_databricks_cli_token_source_absolute_path(config):
    config.databricks_cli_path = "/absolute/path/to/cli"
    ts = DatabricksCliTokenSource(config)
    assert ts._cmd[0] == config.databricks_cli_path


def test_databricks_cli_token_source_not_installed(config, monkeypatch):
    monkeypatch.setenv("PATH", "whatever")
    with pytest.raises(FileNotFoundError, match="not installed"):
        DatabricksCliTokenSource(config)


@pytest.mark.parametrize(
    "date_string,expected",
    [
        ("2023-12-01T15:19:48.007742617Z", datetime(2023, 12, 1, 15, 19, 48)),
        ("2023-12-05T15:59:01.40081+11:00", datetime(2023, 12, 5, 15, 59, 1)),
        ("2023-12-06 10:06:05", datetime(2023, 12, 6, 10, 6, 5)),
    ],
)
def test_databricks_cli_token_parse_expiry(date_string, expected):
    assert CliTokenSource._parse_expiry(date_string) == expected


# The script pip writes for the legacy CLI's entry point.
LEGACY_CLI_ENTRY_POINT = r"""#!/opt/databricks-cli/bin/python
# -*- coding: utf-8 -*-
import re
import sys
from databricks_cli.cli import cli
if __name__ == '__main__':
    sys.argv[0] = re.sub(r'(-script\.pyw|\.exe)?$', '', sys.argv[0])
    sys.exit(cli())
"""


def write_small_dummy_executable(path: pathlib.Path, content: str = LEGACY_CLI_ENTRY_POINT):
    if platform.system() == "Windows":
        cli = path.joinpath("databricks.exe")
        cli.touch()
        cli.write_text(content)
    else:
        cli = path.joinpath("databricks")
        cli.write_text(content)
        cli.chmod(0o755)
    assert cli.stat().st_size < 1024
    return cli


def write_large_dummy_executable(path: pathlib.Path):
    cli = path.joinpath("databricks")

    # Generate a long random string to inflate the file size.
    random_string = "".join(random.choice(string.ascii_letters) for i in range(1024 * 1024))
    cli.write_text(
        """#!/bin/sh
cat <<EOF
{
"access_token": "token",
"token_type": "Bearer",
"expiry": "2023-05-22T00:00:00.000000+00:00"
}
EOF
exit 0
"""
        + random_string
    )
    cli.chmod(0o755)
    assert cli.stat().st_size >= (1024 * 1024)
    return cli


@pytest.mark.parametrize("name", ["cli", "main"])
def test_databricks_cli_token_source_installed_legacy(config, monkeypatch, tmp_path, name):
    write_small_dummy_executable(tmp_path, LEGACY_CLI_ENTRY_POINT.replace("import cli", f"import {name}"))
    monkeypatch.setenv("PATH", tmp_path.as_posix())
    with pytest.raises(FileNotFoundError, match="version <0.100.0 detected"):
        DatabricksCliTokenSource(config)


def test_databricks_cli_token_source_find_small_wrapper(monkeypatch, tmp_path):
    # Mentions the legacy package name, but is not one of its entry points.
    content = (
        '#!/bin/sh\n# Replaces databricks_cli (databricks-cli on PyPI).\nexec /opt/databricks/bin/databricks "$@"\n'
    )
    cli = write_small_dummy_executable(tmp_path, content)
    monkeypatch.setenv("PATH", tmp_path.as_posix())
    assert DatabricksCliTokenSource._find_executable(cli.name) == str(cli.resolve())


def test_databricks_cli_token_source_installed_legacy_with_symlink(config, monkeypatch, tmp_path):
    dir1 = tmp_path.joinpath("dir1")
    dir2 = tmp_path.joinpath("dir2")
    dir1.mkdir()
    dir2.mkdir()

    if platform.system() == "Windows":
        (dir1 / "databricks.exe").symlink_to(write_small_dummy_executable(dir2))
    else:
        (dir1 / "databricks").symlink_to(write_small_dummy_executable(dir2))

    path = pathlib.Path(dir1)
    path = str(path)
    monkeypatch.setenv("PATH", path)

    with pytest.raises(FileNotFoundError, match="version <0.100.0 detected"):
        DatabricksCliTokenSource(config)


def test_databricks_cli_token_source_installed_new(config, monkeypatch, tmp_path):
    write_large_dummy_executable(tmp_path)
    monkeypatch.setenv("PATH", tmp_path.as_posix())
    DatabricksCliTokenSource(config)


def test_databricks_cli_token_source_installed_both(config, monkeypatch, tmp_path):
    dir1 = tmp_path.joinpath("dir1")
    dir2 = tmp_path.joinpath("dir2")
    dir1.mkdir()
    dir2.mkdir()

    write_small_dummy_executable(dir1)
    write_large_dummy_executable(dir2)

    # Resolve small before large.
    monkeypatch.setenv("PATH", str(os.pathsep).join([dir1.as_posix(), dir2.as_posix()]))
    DatabricksCliTokenSource(config)

    # Resolve large before small.
    monkeypatch.setenv("PATH", str(os.pathsep).join([dir2.as_posix(), dir1.as_posix()]))
    DatabricksCliTokenSource(config)


# A legacy CLI is skipped, but otherwise the first CLI in PATH wins.
@pytest.mark.parametrize(
    "order, want",
    [
        (["legacy", "shim", "regular"], "shim"),
        (["shim", "regular"], "shim"),
        (["regular", "shim"], "regular"),
    ],
)
def test_databricks_cli_token_source_find_executable_path_order(monkeypatch, tmp_path, order, want):
    contents = {
        "legacy": LEGACY_CLI_ENTRY_POINT.encode(),
        "shim": b'#!/bin/sh\nexec /opt/databricks/bin/databricks "$@"\n',
        "regular": bytes(1024 * 1024),
    }
    for name, content in contents.items():
        tmp_path.joinpath(name).mkdir()
        tmp_path.joinpath(name, "databricks").write_bytes(content)
    monkeypatch.setenv("PATH", os.pathsep.join(tmp_path.joinpath(name).as_posix() for name in order))
    want_path = tmp_path.joinpath(want, "databricks").resolve()
    assert DatabricksCliTokenSource._find_executable("databricks") == str(want_path)


def test_databricks_cli_credential_provider_not_installed(config, monkeypatch):
    monkeypatch.setenv("PATH", "whatever")
    assert databricks_cli(config) is None


def test_databricks_cli_credential_provider_installed_legacy(config, monkeypatch, tmp_path):
    write_small_dummy_executable(tmp_path)
    monkeypatch.setenv("PATH", tmp_path.as_posix())
    assert databricks_cli(config) is None


def test_databricks_cli_credential_provider_installed_new(config, monkeypatch, tmp_path, mocker):
    get_mock = mocker.patch(
        "databricks.sdk.credentials_provider.CliTokenSource.refresh",
        return_value=Token(
            access_token="token",
            token_type="Bearer",
            expiry=datetime(2023, 5, 22, 0, 0, 0),
        ),
    )
    write_large_dummy_executable(tmp_path)
    path = str(os.pathsep).join([tmp_path.as_posix(), os.environ["PATH"]])
    path = pathlib.Path(path)
    path = str(path)
    monkeypatch.setenv("PATH", path)

    assert databricks_cli(config) is not None
    assert get_mock.call_count == 1


def _make_jwt(claims: dict) -> str:
    """Build a fake JWT (header.payload.signature) with the given claims."""
    header = base64.urlsafe_b64encode(json.dumps({"alg": "none"}).encode()).rstrip(b"=").decode()
    payload = base64.urlsafe_b64encode(json.dumps(claims).encode()).rstrip(b"=").decode()
    return f"{header}.{payload}.sig"


@pytest.mark.parametrize(
    "token_claims, configured_scopes, auth_type, expect",
    [
        # Exact match (offline_access filtered out)
        ({"scope": "sql offline_access"}, ["sql"], None, "credentials"),
        # Mismatch with explicit auth → hard error
        ({"scope": "all-apis offline_access"}, ["sql"], "databricks-cli", "error"),
        # Mismatch in default chain → falls through so other providers get a chance
        ({"scope": "all-apis offline_access"}, ["sql"], None, "fallthrough"),
        # offline_access on token only — still equivalent
        ({"scope": "all-apis offline_access"}, ["all-apis"], None, "credentials"),
        # offline_access in config only — still equivalent
        ({"scope": "all-apis"}, ["all-apis", "offline_access"], None, "credentials"),
        # No scopes configured — skip validation
        ({"scope": "all-apis"}, None, None, "credentials"),
        # scope claim as list instead of string
        ({"scope": ["sql", "offline_access"]}, ["sql"], None, "credentials"),
    ],
    ids=[
        "match",
        "mismatch_explicit_auth",
        "mismatch_default_chain_fallthrough",
        "offline_access_on_token_only",
        "offline_access_in_config_only",
        "no_scopes_configured",
        "scope_as_list",
    ],
)
def test_databricks_cli_scope_validation(
    config, monkeypatch, tmp_path, mocker, token_claims, configured_scopes, auth_type, expect
):
    mocker.patch(
        "databricks.sdk.credentials_provider.CliTokenSource.refresh",
        return_value=Token(access_token=_make_jwt(token_claims), token_type="Bearer", expiry=datetime(2023, 5, 22)),
    )
    write_large_dummy_executable(tmp_path)
    monkeypatch.setenv("PATH", str(os.pathsep).join([tmp_path.as_posix(), os.environ["PATH"]]))
    if configured_scopes is not None:
        # sorted() to match _parse_scopes transform applied during real Config construction
        config.scopes = sorted(configured_scopes)
    if auth_type is not None:
        config.auth_type = auth_type

    if expect == "error":
        with pytest.raises(ValueError, match="do not match the configured scopes"):
            databricks_cli(config)
    elif expect == "fallthrough":
        assert databricks_cli(config) is None
    else:
        assert databricks_cli(config) is not None


def test_databricks_cli_scope_validation_error_message(config, monkeypatch, tmp_path, mocker):
    mocker.patch(
        "databricks.sdk.credentials_provider.CliTokenSource.refresh",
        return_value=Token(
            access_token=_make_jwt({"scope": "all-apis"}), token_type="Bearer", expiry=datetime(2023, 5, 22)
        ),
    )
    write_large_dummy_executable(tmp_path)
    monkeypatch.setenv("PATH", str(os.pathsep).join([tmp_path.as_posix(), os.environ["PATH"]]))
    # sorted() to match _parse_scopes transform applied during real Config construction
    config.scopes = sorted(["sql", "offline_access"])
    config.auth_type = "databricks-cli"

    with pytest.raises(
        ValueError,
        match=r"Please re-authenticate with the desired scopes by running `databricks auth login` with the --scopes flag",
    ):
        databricks_cli(config)


def test_extra_and_upstream_user_agent(monkeypatch):
    class MockUname:
        @property
        def system(self):
            return "TestOS"

    # Clear all environment variables and cached providers.
    for k in os.environ:
        monkeypatch.delenv(k, raising=False)
    monkeypatch.setattr(useragent, "_extra", [])
    monkeypatch.setattr(useragent, "_cicd_provider", None)
    monkeypatch.setattr(useragent, "_agent_provider", None)
    monkeypatch.setattr(useragent, "_meta_harness_provider", None)

    monkeypatch.setattr(platform, "python_version", lambda: "3.0.0")
    monkeypatch.setattr(platform, "uname", MockUname)
    monkeypatch.setattr(ssl, "OPENSSL_VERSION", "OpenSSL 3.0.13 30 Jan 2024")
    monkeypatch.setenv("DATABRICKS_SDK_UPSTREAM", "upstream-product")
    monkeypatch.setenv("DATABRICKS_SDK_UPSTREAM_VERSION", "0.0.1")
    monkeypatch.setenv("DATABRICKS_RUNTIME_VERSION", "13.1 anything/else")

    config = (
        Config(
            host="http://localhost",
            username="something",
            password="something",
            product="test",
            product_version="0.0.0",
        )
        .with_user_agent_extra("test-extra-1", "1")
        .with_user_agent_extra("test-extra-2", "2")
    )

    assert config.user_agent == (
        f"test/0.0.0 databricks-sdk-py/{__version__} python/3.0.0 os/testos openssl/3.0.13 auth/basic"
        " test-extra-1/1 test-extra-2/2 upstream/upstream-product upstream-version/0.0.1 runtime/13.1-anything-else"
    )


def test_config_copy_shallow_copies_credential_provider():
    class TestCredentialsStrategy(CredentialsStrategy):
        def __init__(self):
            super().__init__()
            self._token = "token1"

        def auth_type(self) -> str:
            return "test"

        def __call__(self, cfg: "Config") -> CredentialsProvider:
            return lambda: {"token": self._token}

        def refresh(self):
            self._token = "token2"

    credentials_strategy = TestCredentialsStrategy()
    config = Config(credentials_strategy=credentials_strategy)
    config_copy = config.copy()

    assert config.authenticate()["token"] == "token1"
    assert config_copy.authenticate()["token"] == "token1"

    credentials_strategy.refresh()

    assert config.authenticate()["token"] == "token2"
    assert config_copy.authenticate()["token"] == "token2"
    assert config._credentials_strategy == config_copy._credentials_strategy


def test_config_accounts_aws_is_accounts_host(config):
    config.host = "https://accounts.cloud.databricks.com"
    assert config.is_account_client


def test_config_accounts_dod_is_accounts_host(config):
    config.host = "https://accounts-dod.cloud.databricks.us"
    assert config.is_account_client


def test_config_workspace_is_not_accounts_host(config):
    config.host = "https://westeurope.azuredatabricks.net"
    assert not config.is_account_client


# This test uses the fake file system to avoid interference from local default profile.
def test_config_can_be_subclassed(fake_fs):
    class DatabricksConfig(Config):
        def __init__(self):
            super().__init__()

    with pytest.raises(ValueError):  # As opposed to `KeyError`.
        DatabricksConfig()


def test_config_parsing_non_string_env_vars(monkeypatch):
    monkeypatch.setenv("DATABRICKS_DEBUG_TRUNCATE_BYTES", "100")
    c = Config(host="http://localhost", credentials_strategy=noop_credentials)
    assert c.debug_truncate_bytes == 100


def test_access_control_list(config, requests_mock):
    requests_mock.post(
        "http://localhost/api/2.2/jobs/create",
        request_headers={"User-Agent": config.user_agent},
    )

    w = WorkspaceClient(config=config)
    w.jobs.create(access_control_list=[AccessControlRequest(group_name="group")])

    assert requests_mock.call_count == 1
    assert requests_mock.called
    assert requests_mock.last_request.json() == {"access_control_list": [{"group_name": "group"}]}


def test_shares(config, requests_mock):
    requests_mock.patch(
        "http://localhost/api/2.1/unity-catalog/shares/jobId/permissions",
        request_headers={"User-Agent": config.user_agent},
    )

    w = WorkspaceClient(config=config)
    w.shares.update_permissions(name="jobId", changes=[PermissionsChange(principal="principal")])

    assert requests_mock.call_count == 1
    assert requests_mock.called
    assert requests_mock.last_request.json() == {"changes": [{"principal": "principal"}]}


def test_deletes(config, requests_mock):
    requests_mock.delete(
        "http://localhost/api/2.0/sql/alerts/alertId",
        request_headers={"User-Agent": config.user_agent},
        text="null",
    )

    w = WorkspaceClient(config=config)
    res = w.alerts.delete(id="alertId")

    assert requests_mock.call_count == 1
    assert requests_mock.called

    assert res is None


@pytest.mark.parametrize(
    "status_code,headers,body,expected_error",
    [
        (
            401,
            {},
            {
                "error_code": "UNAUTHORIZED",
                "message": "errorMessage",
            },
            errors.Unauthenticated(
                "errorMessage. Config: host=http://localhost, auth_type=noop",
                error_code="UNAUTHORIZED",
            ),
        ),
        (
            403,
            {},
            {
                "error_code": "FORBIDDEN",
                "message": "errorMessage",
            },
            errors.PermissionDenied(
                "errorMessage. Config: host=http://localhost, auth_type=noop",
                error_code="FORBIDDEN",
            ),
        ),
    ],
)
def test_error(config, requests_mock, status_code, headers, body, expected_error):
    client = ApiClient(config)
    requests_mock.get("/test", json=body, status_code=status_code, headers=headers)
    with pytest.raises(DatabricksError) as raised:
        client.do("GET", "/test", headers={"test": "test"})
    actual = raised.value
    assert isinstance(actual, type(expected_error))
    assert str(actual) == str(expected_error)
    assert actual.error_code == expected_error.error_code
    assert actual.retry_after_secs == expected_error.retry_after_secs
    expected_error_infos, actual_error_infos = (
        expected_error.get_error_info(),
        actual.get_error_info(),
    )
    assert len(expected_error_infos) == len(actual_error_infos)
    for expected, actual in zip(expected_error_infos, actual_error_infos):
        assert expected.type == actual.type
        assert expected.reason == actual.reason
        assert expected.domain == actual.domain
        assert expected.metadata == actual.metadata


def test_github_oidc_flow_works_with_azure(monkeypatch):
    def inner(h: BaseHTTPRequestHandler):
        if "audience=api://AzureADTokenExchange" in h.path:
            auth = h.headers["Authorization"]
            assert "Bearer gh-actions-token" == auth
            h.send_response(200)
            h.end_headers()
            h.wfile.write(b'{"value": "this_is_jwt_token"}')
            return
        if "/oidc/oauth2/v2.0/authorize" == h.path:
            h.send_response(301)
            h.send_header(
                "Location",
                f"http://{h.headers['Host']}/mocked-tenant-id/irrelevant/part",
            )
            h.end_headers()
            return
        if "/mocked-tenant-id/oauth2/token" == h.path:
            h.send_response(200)
            h.end_headers()
            h.wfile.write(b'{"expires_in": 100, "access_token": "this-is-it", "token_type": "Taker"}')

    with http_fixture_server(inner) as host:
        monkeypatch.setenv("ACTIONS_ID_TOKEN_REQUEST_URL", f"{host}/oidc")
        monkeypatch.setenv("ACTIONS_ID_TOKEN_REQUEST_TOKEN", "gh-actions-token")
        azure_environment = AzureEnvironment(
            name=host,
            service_management_endpoint=host + "/",
            resource_manager_endpoint=host + "/",
            active_directory_endpoint=host + "/",
        )
        databricks_environment = DatabricksEnvironment(Cloud.AZURE, "...", azure_environment=azure_environment)
        cfg = Config(
            host=host,
            azure_workspace_resource_id=...,
            azure_client_id="test",
            azure_environment=host,
            databricks_environment=databricks_environment,
        )
        headers = cfg.authenticate()

        assert {"Authorization": "Taker this-is-it"} == headers


@pytest.mark.parametrize(
    ["azure_environment", "expected"],
    [
        ("PUBLIC", ENVIRONMENTS["PUBLIC"]),
        ("USGOVERNMENT", ENVIRONMENTS["USGOVERNMENT"]),
        ("CHINA", ENVIRONMENTS["CHINA"]),
        ("public", ENVIRONMENTS["PUBLIC"]),
        ("usgovernment", ENVIRONMENTS["USGOVERNMENT"]),
        ("china", ENVIRONMENTS["CHINA"]),
        # Kept for historical compatibility
        ("AzurePublicCloud", ENVIRONMENTS["PUBLIC"]),
        ("AzureUSGovernment", ENVIRONMENTS["USGOVERNMENT"]),
        ("AzureChinaCloud", ENVIRONMENTS["CHINA"]),
    ],
)
def test_azure_environment(azure_environment, expected):
    c = Config(
        credentials_strategy=noop_credentials,
        azure_workspace_resource_id="...",
        azure_environment=azure_environment,
    )
    assert c.arm_environment == expected
