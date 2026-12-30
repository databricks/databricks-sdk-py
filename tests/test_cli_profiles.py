import json
import subprocess
from datetime import datetime, timedelta
from pathlib import Path
from typing import Any, Dict, Iterator, Optional, Tuple

import pytest
import requests

from databricks.sdk import credentials_provider, oauth
from databricks.sdk.config import Config


_CLI = "/synthetic/databricks"
_HOST = "https://profiles.test"
_VERSION = subprocess.CompletedProcess([], 0, b'{"Major":0,"Minor":296,"Patch":0}')
_TOKEN = subprocess.CompletedProcess(
    [], 0, b'{"token_type":"Bearer","access_token":"ordinary","expiry":"2099-01-01T00:00:00Z"}'
)
_REFRESHED_TOKEN = subprocess.CompletedProcess(
    [], 0, b'{"token_type":"Bearer","access_token":"refreshed","expiry":"2099-01-01T00:00:00Z"}'
)
_PROFILES = """[DEFAULT]
host = https://profiles.test
group_id = file-group

[saved]
host = https://profiles.test
group_id = file-group

"""
_HOST_COMMAND = [_CLI, "auth", "token", "--host", _HOST, "--force-refresh"]
_PROFILE_COMMAND = [_CLI, "auth", "token", "--profile", "saved", "--force-refresh"]
_CODE_GROUP_ERROR = (
    "Databricks CLI authentication does not support group_id supplied in code. "
    "Run `databricks auth login --profile <name> --group-id <id>` to choose the group."
)


@credentials_provider.oauth_credentials_strategy("independent", [])
def _independent(cfg: Config) -> credentials_provider.OAuthCredentialsProvider:
    token = oauth.Token(access_token=f"independent-{cfg.group_id}", token_type="Bearer")
    return credentials_provider.OAuthCredentialsProvider(
        lambda: {"Authorization": f"Bearer {token.access_token}"}, lambda: token
    )


@pytest.fixture
def cli(tmp_path: Path, monkeypatch: pytest.MonkeyPatch, mocker: Any) -> Iterator[Tuple[Path, Any]]:
    for attr in Config.attributes():
        for name in [attr.env, *attr.env_aliases]:
            if name:
                monkeypatch.delenv(name, raising=False)
    profile = tmp_path / "profiles.ini"
    profile.write_text(_PROFILES)
    monkeypatch.setenv("DATABRICKS_CONFIG_FILE", str(profile))
    # Synthetic profiles have no metadata service and must not make network requests.
    metadata = requests.Response()
    metadata.status_code = 404
    metadata.headers["Content-Type"] = "application/json"
    metadata._content = b'{"error_code":"NOT_FOUND","message":"Synthetic host has no metadata"}'
    mocker.patch("requests.Session.send", return_value=metadata)
    mocker.patch("databricks.sdk.credentials_provider.DatabricksCliTokenSource._find_executable", return_value=_CLI)
    run = mocker.patch(
        "databricks.sdk.credentials_provider._run_subprocess", side_effect=[_VERSION, _TOKEN, _REFRESHED_TOKEN]
    )
    credentials_provider.DatabricksCliTokenSource._probe_cli_version.cache_clear()
    yield profile, run
    credentials_provider.DatabricksCliTokenSource._probe_cli_version.cache_clear()


@pytest.mark.parametrize("auth_type", [None, "databricks-cli"], ids=["auto", "explicit"])
@pytest.mark.parametrize(
    "options,env,minor,expected",
    [
        pytest.param({"profile": "saved"}, {}, 296, ("file-group", _PROFILE_COMMAND), id="named-file"),
        pytest.param({}, {}, 296, ("file-group", _HOST_COMMAND), id="unnamed-file"),
        pytest.param(
            {"profile": "saved"},
            {"DATABRICKS_GROUP_ID": "file-group"},
            296,
            ("file-group", _PROFILE_COMMAND),
            id="equal-env",
        ),
        pytest.param(
            {"profile": "saved"},
            {"DATABRICKS_GROUP_ID": "env-group"},
            296,
            ("env-group", _PROFILE_COMMAND),
            id="env-overrides-file",
        ),
        pytest.param(
            {"host": _HOST},
            {"DATABRICKS_GROUP_ID": "env-group"},
            296,
            ("env-group", _HOST_COMMAND),
            id="unnamed-env",
        ),
        pytest.param(
            {"host": "https://accounts.cloud.databricks.com", "account_id": "account"},
            {"DATABRICKS_GROUP_ID": "env-group"},
            296,
            (
                "env-group",
                [
                    _CLI,
                    "auth",
                    "token",
                    "--host",
                    "https://accounts.cloud.databricks.com",
                    "--account-id",
                    "account",
                    "--force-refresh",
                ],
            ),
            id="accounts",
        ),
        pytest.param(
            {"profile": "saved"},
            {},
            200,
            ("file-group", [_CLI, "auth", "token", "--host", _HOST]),
            id="old-cli-host-fallback",
        ),
        pytest.param({"profile": "saved", "group_id": ""}, {}, 296, ("", _PROFILE_COMMAND), id="empty-code-group"),
    ],
)
def test_cli_group_uses_ordinary_auth(
    cli: Tuple[Path, Any],
    monkeypatch: pytest.MonkeyPatch,
    auth_type: Optional[str],
    options: Dict[str, Any],
    env: Dict[str, str],
    minor: int,
    expected: Tuple[str, list],
) -> None:
    _, run = cli
    version = subprocess.CompletedProcess([], 0, json.dumps({"Major": 0, "Minor": minor, "Patch": 0}).encode())
    run.side_effect = [version, _TOKEN, _REFRESHED_TOKEN]
    for name, value in env.items():
        monkeypatch.setenv(name, value)
    # Keep discovery/error handling real while excluding ambient cloud providers.
    strategy = credentials_provider.DefaultCredentials()
    strategy._auth_providers = [credentials_provider.databricks_cli, _independent]
    cfg = Config(auth_type=auth_type, credentials_strategy=strategy, disable_async_token_refresh=True, **options)
    headers = [cfg.authenticate()]
    cfg.oauth_token().expiry = datetime.now() - timedelta(hours=1)
    headers.extend([cfg.authenticate(), cfg.authenticate()])
    group, command = expected
    assert {
        "group": cfg.group_id,
        "auth_type": cfg.auth_type,
        "headers": headers,
        "argv": [call.args[0] for call in run.call_args_list],
    } == {
        "group": group,
        "auth_type": "databricks-cli",
        "headers": [
            {"Authorization": "Bearer ordinary"},
            {"Authorization": "Bearer refreshed"},
            {"Authorization": "Bearer refreshed"},
        ],
        "argv": [[_CLI, "version", "--output", "json"], command, command],
    }


@pytest.mark.parametrize("auth_type", [None, "databricks-cli"], ids=["auto", "explicit"])
@pytest.mark.parametrize(
    "options",
    [{"profile": "saved", "group_id": "file-group"}, {"host": _HOST, "group_id": "code-group"}],
    ids=["equal-file", "unnamed"],
)
def test_builtin_cli_rejects_code_group_before_invocation(
    cli: Tuple[Path, Any], auth_type: Optional[str], options: Dict[str, str], mocker: Any
) -> None:
    _, run = cli
    mocker.patch(
        "databricks.sdk.credentials_provider.DatabricksCliTokenSource._find_executable",
        side_effect=FileNotFoundError("synthetic missing CLI"),
    )
    strategy = credentials_provider.DefaultCredentials()
    strategy._auth_providers = [credentials_provider.databricks_cli, _independent]
    with pytest.raises(ValueError) as error:
        Config(auth_type=auth_type, credentials_strategy=strategy, **options)
    assert {"error": str(error.value).split(". Config:")[0], "argv": run.call_args_list} == {
        "error": f"default auth: databricks-cli: {_CODE_GROUP_ERROR.rstrip('.')}",
        "argv": [],
    }


@pytest.mark.parametrize(
    "strategy",
    [_independent, credentials_provider.OauthCredentialsStrategy("databricks-cli", _independent)],
    ids=["independent", "custom-named-cli"],
)
def test_code_group_preserves_custom_credentials(cli: Tuple[Path, Any], strategy: Any) -> None:
    _, run = cli
    cfg = Config(profile="saved", group_id="file-group", credentials_strategy=strategy)
    assert {
        "group": cfg.group_id,
        "auth_type": cfg.auth_type,
        "headers": cfg.authenticate(),
        "argv": run.call_args_list,
    } == {
        "group": "file-group",
        "auth_type": strategy.auth_type(),
        "headers": {"Authorization": "Bearer independent-file-group"},
        "argv": [],
    }


@pytest.mark.parametrize(
    "responses,expected",
    [
        pytest.param(
            [subprocess.CalledProcessError(1, [], output=b"", stderr=b"databricks OAuth is not available")],
            {"headers": [{"Authorization": "Bearer independent-file-group"}] * 2, "error": None},
            id="initial-oauth-unavailable-falls-through",
        ),
        pytest.param(
            [subprocess.CalledProcessError(1, [], output=b"", stderr=b"synthetic failure")],
            {"headers": [], "error": "default auth: databricks-cli: cannot get access token: synthetic failure"},
            id="initial-error",
        ),
        pytest.param(
            [_TOKEN, subprocess.CalledProcessError(1, [], output=b"", stderr=b"databricks OAuth is not available")],
            {
                "headers": [{"Authorization": "Bearer ordinary"}],
                "error": "cannot get access token: databricks OAuth is not available",
            },
            id="refresh-error",
        ),
    ],
)
def test_cli_group_preserves_errors(cli: Tuple[Path, Any], responses: list, expected: Dict[str, Any]) -> None:
    _, run = cli
    run.side_effect = [_VERSION, *responses]
    strategy = credentials_provider.DefaultCredentials()
    strategy._auth_providers = [credentials_provider.databricks_cli, _independent]
    actual: Dict[str, Any] = {"headers": [], "error": None}
    try:
        cfg = Config(profile="saved", credentials_strategy=strategy, disable_async_token_refresh=True)
        actual["headers"].append(cfg.authenticate())
        cfg.oauth_token().expiry = datetime.now() - timedelta(hours=1)
        actual["headers"].append(cfg.authenticate())
    except (ValueError, OSError) as error:
        actual["error"] = str(error).split(". Config:")[0]
    actual["argv"] = [call.args[0] for call in run.call_args_list]
    assert actual == {
        **expected,
        "argv": [[_CLI, "version", "--output", "json"], *([_PROFILE_COMMAND] * len(responses))],
    }


@pytest.mark.parametrize(
    "options,copy_method,expected_error",
    [
        pytest.param({}, "deep_copy", None, id="deep-file-origin"),
        pytest.param(
            {"group_id": "file-group"},
            "deep_copy",
            f"default auth: databricks-cli: {_CODE_GROUP_ERROR}",
            id="deep-code-origin",
        ),
        pytest.param({}, "copy", f"default auth: databricks-cli: {_CODE_GROUP_ERROR}", id="shallow-shared-origin"),
    ],
)
def test_cli_group_origin_follows_copied_config(
    cli: Tuple[Path, Any],
    options: Dict[str, str],
    copy_method: str,
    expected_error: Optional[str],
) -> None:
    _, run = cli
    original = Config(profile="saved", credentials_strategy=_independent, **options)
    copied = getattr(original, copy_method)()
    original.group_id = "file-group"
    copied._credentials_strategy = credentials_provider.DefaultCredentials()
    copied.auth_type = "databricks-cli"
    actual: Dict[str, Any] = {"headers": None, "error": None}
    try:
        copied.init_auth()
        actual["headers"] = copied.authenticate()
    except ValueError as error:
        actual["error"] = str(error)
    actual["argv"] = [call.args[0] for call in run.call_args_list]
    if expected_error:
        assert actual == {"headers": None, "error": expected_error, "argv": []}
    else:
        assert actual == {
            "headers": {"Authorization": "Bearer ordinary"},
            "error": None,
            "argv": [[_CLI, "version", "--output", "json"], _PROFILE_COMMAND],
        }
