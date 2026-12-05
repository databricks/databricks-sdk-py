import os
from io import BytesIO
from pathlib import Path

import pytest as pytest

from databricks.sdk.dbutils import FileInfo as DBUtilsFileInfo
from databricks.sdk.service.files import FileInfo, ReadResponse

from .conftest import raises


@pytest.fixture
def dbutils(config):
    from databricks.sdk.dbutils import RemoteDbUtils

    return RemoteDbUtils(config)


def test_fs_cp(dbutils, mocker):
    inner = mocker.patch("databricks.sdk.mixins.files.DbfsExt.copy")

    dbutils.fs.cp("a", "b", recurse=True)

    inner.assert_called_with("a", "b", recursive=True)


def test_fs_head(dbutils, mocker):
    inner = mocker.patch(
        "databricks.sdk.service.files.DbfsAPI.read",
        return_value=ReadResponse(data="aGVsbG8=", bytes_read=5),
    )
    inner2 = mocker.patch(
        "databricks.sdk.service.files.DbfsAPI.get_status",
        return_value=FileInfo(path="a", is_dir=False, file_size=5),
    )

    result = dbutils.fs.head("a")

    inner.assert_called_with("a", length=65536, offset=0)
    inner2.assert_called_with("a")
    assert result == "hello"


def test_fs_ls(dbutils, mocker):
    inner = mocker.patch(
        "databricks.sdk.service.files.DbfsAPI.list",
        return_value=[
            FileInfo(path="a/b", file_size=10, modification_time=20),
            FileInfo(path="a/c", file_size=30, modification_time=40),
        ],
    )
    mocker.patch(
        "databricks.sdk.service.files.DbfsAPI.get_status",
        side_effect=[
            FileInfo(path="a", is_dir=True, file_size=5),
            FileInfo(path="a/b", is_dir=False, file_size=5),
            FileInfo(path="a/c", is_dir=False, file_size=5),
        ],
    )

    result = dbutils.fs.ls("a")

    inner.assert_called_with("a")
    assert len(result) == 2
    assert result[0] == DBUtilsFileInfo("a/b", "b", 10, 20)
    assert result[1] == DBUtilsFileInfo("a/c", "c", 30, 40)


def test_fs_mkdirs(dbutils, mocker):
    inner = mocker.patch("databricks.sdk.service.files.DbfsAPI.mkdirs")

    dbutils.fs.mkdirs("a")

    inner.assert_called_with("a")


def test_fs_mv(dbutils, mocker):
    inner = mocker.patch("databricks.sdk.mixins.files.DbfsExt.move_")

    dbutils.fs.mv("a", "b")

    inner.assert_called_with("a", "b", recursive=False, overwrite=True)


def test_fs_put(dbutils, mocker):
    class _MockOpen:
        _written = None

        def __enter__(self):
            return self

        def __exit__(self, *ignored):
            pass

        def write(self, contents):
            self._written = contents

    mock_open = _MockOpen()
    inner = mocker.patch("databricks.sdk.mixins.files.DbfsExt.open", return_value=mock_open)

    dbutils.fs.put("a", "b")

    inner.assert_called_with("a", overwrite=False, write=True)
    assert mock_open._written == b"b"


def test_fs_rm(dbutils, mocker):
    inner = mocker.patch("databricks.sdk.service.files.DbfsAPI.delete")
    mocker.patch(
        "databricks.sdk.service.files.DbfsAPI.get_status",
        return_value=FileInfo(path="a", is_dir=False, file_size=5),
    )

    dbutils.fs.rm("a")

    inner.assert_called_with("a", recursive=False)


def test_fs_cp_accepts_path_objects(dbutils, mocker):
    inner = mocker.patch("databricks.sdk.mixins.files.DbfsExt.copy")

    dbutils.fs.cp(Path("a"), Path("b"), recurse=True)

    inner.assert_called_with("a", "b", recursive=True)


def test_fs_cp_accepts_custom_path_like(dbutils, mocker):
    class CustomPath(os.PathLike):
        def __fspath__(self):
            return "custom/path"

    inner = mocker.patch("databricks.sdk.mixins.files.DbfsExt.copy")

    dbutils.fs.cp(CustomPath(), Path("b"))

    inner.assert_called_with("custom/path", "b", recursive=False)


def test_fs_head_accepts_path_objects(dbutils, mocker):
    inner = mocker.patch(
        "databricks.sdk.mixins.files.DbfsExt.download",
        return_value=BytesIO(b"hello"),
    )

    result = dbutils.fs.head(Path("a"))

    inner.assert_called_with("a")
    assert result == "hello"


def test_fs_ls_accepts_path_objects(dbutils, mocker):
    inner = mocker.patch(
        "databricks.sdk.mixins.files.DbfsExt.list",
        return_value=[
            FileInfo(path="a/b", file_size=10, modification_time=20),
            FileInfo(path="a/c", file_size=30, modification_time=40),
        ],
    )

    result = dbutils.fs.ls(Path("a"))

    inner.assert_called_with("a")
    assert result == [
        DBUtilsFileInfo("a/b", "b", 10, 20),
        DBUtilsFileInfo("a/c", "c", 30, 40),
    ]


def test_fs_mkdirs_accepts_path_objects(dbutils, mocker):
    inner = mocker.patch("databricks.sdk.mixins.files.DbfsExt.mkdirs")

    dbutils.fs.mkdirs(Path("a"))

    inner.assert_called_with("a")


def test_fs_mv_accepts_path_objects(dbutils, mocker):
    inner = mocker.patch("databricks.sdk.mixins.files.DbfsExt.move_")

    dbutils.fs.mv(Path("a"), Path("b"))

    inner.assert_called_with("a", "b", recursive=False, overwrite=True)


def test_fs_put_accepts_path_objects(dbutils, mocker):
    inner = mocker.patch(
        "databricks.sdk.mixins.files.DbfsExt.open",
        return_value=BytesIO(),
    )

    dbutils.fs.put(Path("a"), "b")

    inner.assert_called_with("a", overwrite=False, write=True)


def test_fs_rm_accepts_path_objects(dbutils, mocker):
    inner = mocker.patch("databricks.sdk.mixins.files.DbfsExt.delete")

    dbutils.fs.rm(Path("a"))

    inner.assert_called_with("a", recursive=False)


@raises("cluster_id is required in the configuration. Config: host=http://localhost, auth_type=noop")
def test_fs_mount_without_cluster_fails(dbutils):
    dbutils.fs.mount("s3://foo", "bar")


@pytest.fixture
def dbutils_proxy(mocker):
    from databricks.sdk.core import Config
    from databricks.sdk.dbutils import RemoteDbUtils
    from databricks.sdk.service._internal import Wait
    from databricks.sdk.service.compute import (
        ClusterDetails,
        CommandStatus,
        CommandStatusResponse,
        Created,
        Language,
        Results,
        State,
    )

    from .conftest import noop_credentials

    cluster_get = mocker.patch(
        "databricks.sdk.service.compute.ClustersAPI.get",
        return_value=ClusterDetails(state=State.RUNNING),
    )
    context_create = mocker.patch(
        "databricks.sdk.service.compute.CommandExecutionAPI.create",
        return_value=Wait(lambda **kwargs: Created("y")),
    )

    def inner(results_data: any, expect_command: str):
        import json

        command_execute = mocker.patch(
            "databricks.sdk.service.compute.CommandExecutionAPI.execute",
            return_value=Wait(
                lambda **kwargs: CommandStatusResponse(
                    results=Results(data=json.dumps(results_data)),
                    status=CommandStatus.FINISHED,
                )
            ),
        )

        def assertions():
            cluster_get.assert_called_with("x")
            context_create.assert_called_with(cluster_id="x", language=Language.PYTHON)
            command_execute.assert_called_with(
                cluster_id="x",
                context_id="y",
                language=Language.PYTHON,
                command=expect_command,
            )

        dbutils = RemoteDbUtils(
            Config(
                host="http://localhost",
                cluster_id="x",
                credentials_strategy=noop_credentials,
            )
        )
        return dbutils, assertions

    return inner


def test_fs_mount(dbutils_proxy):
    command = (
        "\n"
        "        import json\n"
        '        (args, kwargs) = json.loads(\'[["s3://foo", "bar"], {}]\')\n'
        "        result = dbutils.fs.mount(*args, **kwargs)\n"
        "        dbutils.notebook.exit(json.dumps(result))\n"
        "        "
    )
    dbutils, assertions = dbutils_proxy({}, command)

    dbutils.fs.mount("s3://foo", "bar")

    assertions()


def test_fs_update_mount(dbutils_proxy):
    command = (
        "\n"
        "        import json\n"
        '        (args, kwargs) = json.loads(\'[["s3://foo2", "bar"], {}]\')\n'
        "        result = dbutils.fs.updateMount(*args, **kwargs)\n"
        "        dbutils.notebook.exit(json.dumps(result))\n"
        "        "
    )
    dbutils, assertions = dbutils_proxy({}, command)

    dbutils.fs.updateMount("s3://foo2", "bar")

    assertions()


def test_fs_mount_accepts_path_objects(dbutils_proxy):
    command = (
        "\n"
        "        import json\n"
        '        (args, kwargs) = json.loads(\'[["source", "bar"], {}]\')\n'
        "        result = dbutils.fs.mount(*args, **kwargs)\n"
        "        dbutils.notebook.exit(json.dumps(result))\n"
        "        "
    )
    dbutils, assertions = dbutils_proxy({}, command)

    dbutils.fs.mount(Path("source"), Path("bar"))

    assertions()


def test_fs_update_mount_accepts_path_objects(dbutils_proxy):
    command = (
        "\n"
        "        import json\n"
        '        (args, kwargs) = json.loads(\'[["source2", "bar"], {}]\')\n'
        "        result = dbutils.fs.updateMount(*args, **kwargs)\n"
        "        dbutils.notebook.exit(json.dumps(result))\n"
        "        "
    )
    dbutils, assertions = dbutils_proxy({}, command)

    dbutils.fs.updateMount(Path("source2"), Path("bar"))

    assertions()


def test_fs_unmount_accepts_path_objects(dbutils_proxy):
    command = (
        "\n"
        "        import json\n"
        "        (args, kwargs) = json.loads('[[\"bar\"], {}]')\n"
        "        result = dbutils.fs.unmount(*args, **kwargs)\n"
        "        dbutils.notebook.exit(json.dumps(result))\n"
        "        "
    )
    dbutils, assertions = dbutils_proxy({}, command)

    dbutils.fs.unmount(Path("bar"))

    assertions()


def test_fs_mounts(dbutils_proxy):
    command = (
        "\n"
        "        import json\n"
        "        (args, kwargs) = json.loads('[[], {}]')\n"
        "        result = dbutils.fs.mounts(*args, **kwargs)\n"
        "        dbutils.notebook.exit(json.dumps(result))\n"
        "        "
    )
    dbutils, assertions = dbutils_proxy(
        [
            ("a", "b", "c"),
            ("d", "e", "f"),
        ],
        command,
    )

    mounts = dbutils.fs.mounts()

    assert len(mounts) == 2
    assert mounts[0].mountPoint == "a"
    assert mounts[0].source == "b"

    assertions()


def test_any_proxy(dbutils_proxy):
    command = (
        "\n"
        "        import json\n"
        "        (args, kwargs) = json.loads('[[\"a\"], {}]')\n"
        "        result = dbutils.notebook.exit(*args, **kwargs)\n"
        "        dbutils.notebook.exit(json.dumps(result))\n"
        "        "
    )
    dbutils, assertions = dbutils_proxy("a", command)

    param = dbutils.notebook.exit("a")

    assert param == "a"

    assertions()


def test_secrets_get_and_redacting_logs(dbutils, mocker):
    inner = mocker.patch("databricks.sdk.core.ApiClient.do", return_value={"value": "aGVsbG8="})

    value = dbutils.secrets.get("foo", "bar")

    inner.assert_called_with("GET", "/api/2.0/secrets/get", query={"key": "bar", "scope": "foo"})

    assert value == "hello"


def test_jobs_task_values_set(dbutils):
    dbutils.jobs.taskValues.set("key", "value")


def test_jobs_task_values_get(dbutils):
    assert dbutils.jobs.taskValues.get("taskKey", "key", debugValue="debug") == "debug"

    dbutils.jobs.taskValues.set("key", "value")

    # Expect `get` to always return the `debugValue`` when calling outside of a job context and not what was previously set using `set`
    assert dbutils.jobs.taskValues.get("taskKey", "key", debugValue="debug") == "debug"


def test_jobs_task_values_get_throws(dbutils):
    try:
        dbutils.jobs.taskValues.get("taskKey", "key")
        assert False
    except TypeError as e:
        assert str(e) == "Must pass debugValue when calling get outside of a job context. debugValue cannot be None."


def test_dbutils_proxy_overrides(dbutils, mocker, monkeypatch):
    monkeypatch.setenv("DATABRICKS_SOURCE_FILE", "test_source_file")
    mocker.patch(
        "databricks.sdk.dbutils.RemoteDbUtils._cluster_id",
        return_value="test_cluster_id",
    )
    assert dbutils.notebook.entry_point.getDbutils().notebook().getContext().notebookPath().get() == "test_source_file"


@raises("Method 'credentials.getServiceCredentialsProvider' is not supported in the SDK version of DBUtils")
def test_dbutils_credentials_get_service_credential_provider(config, mocker):
    from databricks.sdk.dbutils import RemoteDbUtils

    config.cluster_id = "test_cluster_id"
    dbutils = RemoteDbUtils(config)

    dbutils.credentials.getServiceCredentialsProvider("creds")


def test_dbutils_adds_user_agent(config):
    from databricks.sdk.dbutils import RemoteDbUtils

    # Create dbutils and check that user-agent includes sdk-feature/dbutils
    dbutils = RemoteDbUtils(config)

    assert "dbutils/remote" in dbutils._config.user_agent
