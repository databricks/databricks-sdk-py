"""Which endpoints FilesExt transfers files through, and what a caller sees when they fail.

With experimental_files_ext_enable_endpoints_api, the endpoint list comes from GET /api/2.0/fs/endpoints. Otherwise,
or when the workspace does not answer with a usable list, it is the built-in order.

FakeFilesServer stands in for the hosts a transfer can reach: the workspace (the Files API and the presigned URL
coordination API), the data-plane storage proxy, a Files API 3.0 host (RIG), and cloud storage behind presigned URLs.
It records every operation per endpoint.

The scenario matrix runs every combination of endpoint configuration, endpoint availability and transfer input,
and checks only what a caller sees: the file stored or downloaded, or the error raised. The outcome each scenario
must have comes from the rules in expected_upload and expected_download.
"""

import collections
import io
import itertools
import json
import logging
import os
import platform
from dataclasses import dataclass
from tempfile import TemporaryDirectory
from threading import Event, Lock, Thread
from typing import Callable, Dict, List, Optional, Tuple, Union
from urllib.parse import parse_qs, urlparse

import pytest
import requests
import requests_mock
from urllib3.exceptions import ProtocolError

from databricks.sdk import WorkspaceClient
from databricks.sdk.core import Config
from databricks.sdk.errors.platform import AlreadyExists, InternalError, NotFound, PermissionDenied
from databricks.sdk.mixins import files as files_mixin

from .test_files_utils import NonSeekableBuffer

WORKSPACE = "localhost"
STORAGE_PROXY = "storage-proxy.databricks.com"
RIG = "rig.example.com"
CLOUD = "cloud.example.com"
FILE_PATH = "/Volumes/catalog/schema/volume/file.bin"
LAST_MODIFIED = "Thu, 28 Nov 2024 16:39:14 GMT"
PART_SIZE = 1024

DP_ENTRY = {
    "api": "FILES_API",
    "api_version": "2.0",
    "scheme": "http",
    "hostname": STORAGE_PROXY,
    "multipart_upload_supported": True,
}
RIG_ENTRY = {
    "api": "FILES_API",
    "api_version": "3.0",
    "scheme": "https",
    "hostname": RIG,
    "multipart_upload_supported": True,
}
OFFLOAD_ENTRY = {"api": "IO_OFFLOAD", "scheme": "http", "hostname": WORKSPACE, "multipart_upload_supported": True}
FLOOR_ENTRY = {
    "api": "FILES_API",
    "api_version": "2.0",
    "scheme": "http",
    "hostname": WORKSPACE,
    "multipart_upload_supported": False,
}
# What a data-plane caller gets: storage proxy, then presigned URLs, then the single-shot floor.
DATA_PLANE = [DP_ENTRY, OFFLOAD_ENTRY, FLOOR_ENTRY]
# What a caller that can reach RIG gets: Files API 3.0 there, then presigned URLs, then the single-shot floor.
RIG_PLAN = [RIG_ENTRY, OFFLOAD_ENTRY, FLOOR_ENTRY]

_ERROR_CODES = {
    400: "INVALID_PARAMETER_VALUE",
    403: "PERMISSION_DENIED",
    404: "NOT_FOUND",
    409: "ALREADY_EXISTS",
    500: "INTERNAL_ERROR",
}

# Operations on presigned cloud URLs. They must never carry workspace credentials.
_PRESIGNED_OPS = {"offload.part", "offload.get"}

WORKSPACE_ID_HEADER = "X-Databricks-Workspace-Id"
SPOG_WORKSPACE_ID = "1234"

# Requests that pick the endpoint list or read file metadata rather than transfer data.
_NOT_ENDPOINTS = {"endpoints", "scim", "probe", "workspace"}


class BreakAfter:
    """A download fault: the connection drops after `n` bytes of the body."""

    def __init__(self, n: int):
        self.n = n


class _BreakingBody(io.BytesIO):
    """Serves the first `break_at` bytes, then fails every further read like a dropped connection.

    Covers every read method, since urllib3 may read through any of them.
    """

    def __init__(self, data: bytes, break_at: int):
        super().__init__(data)
        self._break_at = break_at

    def _limit(self, size: Optional[int]) -> int:
        position = self.tell()
        if position >= self._break_at:
            raise ProtocolError("Connection broken: simulated")
        remaining = self._break_at - position
        return remaining if size is None or size < 0 else min(size, remaining)

    def read(self, size: Optional[int] = -1) -> bytes:
        return super().read(self._limit(size))

    def read1(self, size: Optional[int] = -1) -> bytes:
        return super().read1(self._limit(size))

    def readinto(self, buffer) -> int:
        return super().readinto(memoryview(buffer)[: self._limit(len(buffer))])

    def readinto1(self, buffer) -> int:
        return super().readinto1(memoryview(buffer)[: self._limit(len(buffer))])


Fault = Union[int, type, BreakAfter]


def always(fault: Fault) -> Callable[[int], Optional[Fault]]:
    return lambda call: fault


def on_calls(fault: Fault, *calls: int) -> Callable[[int], Optional[Fault]]:
    return lambda call: fault if call in calls else None


class FakeFilesServer:
    def __init__(
        self,
        faults: Optional[Dict[str, Callable[[int], Optional[Fault]]]] = None,
        plan: Optional[List[dict]] = None,
        workspace_id: Optional[str] = None,
    ):
        # The list GET /api/2.0/fs/endpoints answers with; None means the workspace does not serve it.
        self.plan = plan
        # Set, the Databricks hosts are unified (SPOG) hosts that route a request by its workspace ID header, and
        # answer one without it with a 503.
        self.workspace_id = workspace_id
        self.faults = faults or {}
        self.download_content = b""
        self.calls: List[str] = []
        self.counts = collections.Counter()
        self.parts: Dict[str, Dict[int, bytes]] = collections.defaultdict(dict)
        self.stored: Dict[str, bytes] = {}
        self.aborted = set()
        self.ranges: Dict[str, List[Optional[str]]] = collections.defaultdict(list)
        self.credentials: Dict[str, List[bool]] = collections.defaultdict(list)
        self.request_headers: Dict[str, List[Dict[str, str]]] = collections.defaultdict(list)
        self.urls: Dict[str, List[str]] = collections.defaultdict(list)
        # Protocol checks that failed; a client that catches its request errors would otherwise hide them.
        self.violations: List[str] = []
        self._lock = Lock()

    def ops(self, prefix: str) -> List[str]:
        return [op for op in self.calls if op.startswith(prefix)]

    def endpoints_touched(self) -> List[str]:
        """Endpoints in the order they were first used, ignoring the probe and metadata requests."""
        seen = []
        for op in self.calls:
            endpoint = op.split(".")[0]
            if endpoint not in _NOT_ENDPOINTS and endpoint not in seen:
                seen.append(endpoint)
        return seen

    def stored_file(self) -> Optional[bytes]:
        """The file as a caller would read it back, whichever endpoint stored it."""
        assert len(self.stored) <= 1, f"the file was stored by more than one endpoint: {sorted(self.stored)}"
        return next(iter(self.stored.values()), None)

    def assert_credentials(self) -> None:
        for op, sent in self.credentials.items():
            if op in _PRESIGNED_OPS:
                assert not any(sent), f"workspace credentials were sent to a presigned URL ({op})"
            else:
                assert all(sent), f"workspace credentials were missing on {op}"

    def _operation(self, request: requests.Request) -> str:
        url = urlparse(request.url)
        query = parse_qs(url.query)
        host, method, path = url.hostname, request.method, url.path
        if host == WORKSPACE and path == "/api/2.0/fs/endpoints" and method == "GET":
            return "endpoints"
        if host == WORKSPACE and path == "/api/2.0/preview/scim/v2/Me" and method == "GET":
            return "scim"
        if host == STORAGE_PROXY and path == "/api/2.0/fs/files/DatabricksInternal/Probe/fullstack/wis":
            return "probe"
        if path == f"/api/3.0/fs/files{FILE_PATH}":
            assert host == RIG, f"Files API 3.0 request to {host}"
            assert not {"upload_type", "session_token"} & query.keys(), f"2.0 parameters on {request.url}"
            action = query.get("action", [None])[0]
            if method == "POST" and action in ("initiate-upload", "complete-upload", "abort-upload"):
                return f"rig.{action.split('-')[0]}"
            if method == "PUT" and "part_number" in query:
                return "rig.part"
            if method == "PUT":
                return "rig.single"
            if method == "GET":
                return "rig.get"
        if path == f"/api/2.0/fs/files{FILE_PATH}":
            assert host in (WORKSPACE, STORAGE_PROXY), f"Files API 2.0 request to {host}"
            endpoint = "dp" if host == STORAGE_PROXY else None
            action = query.get("action", [None])[0]
            if method == "POST" and action == "initiate-upload":
                return f"{endpoint or 'offload'}.initiate"
            if method == "POST" and action == "complete-upload":
                return f"{endpoint or 'offload'}.complete"
            if method == "POST" and action == "abort-upload":
                assert query.get("upload_type") == ["multipart"], f"abort-upload without upload_type: {request.url}"
                return f"{endpoint or 'offload'}.abort"
            if method == "PUT" and query.get("upload_type") == ["multipart"]:
                return f"{endpoint}.part"
            if method == "PUT":
                return f"{endpoint or 'floor'}.single"
            if method == "GET":
                return f"{endpoint or 'floor'}.get"
            if method == "HEAD" and host == WORKSPACE:
                return "workspace.head"
        if host == WORKSPACE and path == "/api/2.0/fs/create-upload-part-urls":
            return "offload.part-urls"
        if host == WORKSPACE and path == "/api/2.0/fs/create-download-url":
            return "offload.download-url"
        if host == CLOUD and path.startswith("/part/") and method == "PUT":
            return "offload.part"
        if host == CLOUD and path == "/download" and method == "GET":
            return "offload.get"
        raise AssertionError(f"Unexpected request {method} {request.url}")

    def handle(self, request: requests.Request) -> requests.Response:
        op = self._operation(request)
        with self._lock:
            self.calls.append(op)
            self.counts[op] += 1
            call = self.counts[op]
            self.credentials[op].append(request.headers.get("Authorization") is not None)
            self.request_headers[op].append(dict(request.headers))
            self.urls[op].append(request.url)
        # Presigned URLs are cloud storage, which must never see the header.
        expected_workspace_id = None if op in _PRESIGNED_OPS else self.workspace_id
        sent_workspace_id = request.headers.get(WORKSPACE_ID_HEADER)
        if sent_workspace_id != expected_workspace_id:
            with self._lock:
                self.violations.append(
                    f"{op} sent {WORKSPACE_ID_HEADER} {sent_workspace_id!r}, not {expected_workspace_id!r}"
                )
            if expected_workspace_id is not None:
                body = {"error_code": "TEMPORARILY_UNAVAILABLE", "message": f"{op} has no workspace to route to"}
                return requests_mock.create_response(request, status_code=503, json=body)
        fault = self.faults.get(op, lambda _: None)(call)
        if isinstance(fault, type):
            raise fault("simulated network failure")
        if isinstance(fault, int):
            body = {"error_code": _ERROR_CODES.get(fault, "UNKNOWN"), "message": f"simulated {fault} on {op}"}
            return requests_mock.create_response(request, status_code=fault, json=body)
        return self._respond(op, request, fault)

    def _respond(self, op: str, request: requests.Request, fault: Optional[Fault]) -> requests.Response:
        if op == "endpoints":
            if self.plan is None:
                body = {"error_code": "NOT_FOUND", "message": "no endpoints API"}
                return requests_mock.create_response(request, status_code=404, json=body)
            return requests_mock.create_response(request, json={"endpoints": self.plan})
        if op == "scim":
            return requests_mock.create_response(request, json={}, headers={"X-Databricks-Org-Id": "12345"})
        if op == "probe":
            return requests_mock.create_response(request)
        endpoint, action = op.split(".", 1)
        url = urlparse(request.url)
        query = parse_qs(url.query)
        if endpoint == "rig" and action in ("part", "complete", "abort"):
            assert query.get("upload_id") == ["upload-rig"], f"{op} without the upload_id from initiate-upload"
        if endpoint == "rig" and action in ("part", "single"):
            assert request.headers.get("Content-Length") is not None, f"Files API 3.0 requires a Content-Length on {op}"
        if op == "rig.initiate":
            return requests_mock.create_response(request, json={"upload_id": "upload-rig"})
        if action == "initiate":
            return requests_mock.create_response(
                request, json={"multipart_upload": {"session_token": f"token-{endpoint}"}}
            )
        if op == "offload.part-urls":
            body = json.loads(request.body)
            assert body["session_token"] == "token-offload"
            start, count = body["start_part_number"], body["count"]
            urls = [
                {"part_number": n, "url": f"https://{CLOUD}/part/{n}", "headers": []}
                for n in range(start, start + count)
            ]
            return requests_mock.create_response(request, json={"upload_part_urls": urls})
        if action == "part":
            part_number = int(url.path.split("/")[-1]) if endpoint == "offload" else int(query["part_number"][0])
            with self._lock:
                self.parts[endpoint][part_number] = _read_body(request)
            return requests_mock.create_response(request, headers={"ETag": f"etag-{endpoint}-{part_number}"})
        if action == "complete":
            parts = json.loads(request.body)["parts"]
            for part in parts:
                assert part["etag"] == f"etag-{endpoint}-{part['part_number']}"
            numbers = [part["part_number"] for part in parts]
            assert numbers == sorted(self.parts[endpoint]), "complete-upload must list every uploaded part"
            self.stored[endpoint] = b"".join(self.parts[endpoint][n] for n in numbers)
            return requests_mock.create_response(request, json={})
        if action == "abort":
            if endpoint != "rig":
                assert query.get("session_token") == [f"token-{endpoint}"]
            self.aborted.add(endpoint)
            return requests_mock.create_response(request, json={})
        if action == "single":
            self.stored[endpoint] = _read_body(request)
            return requests_mock.create_response(request, json={})
        if op == "offload.download-url":
            return requests_mock.create_response(request, json={"url": f"https://{CLOUD}/download", "headers": []})
        if op == "workspace.head":
            return requests_mock.create_response(
                request,
                headers={
                    "Content-Length": str(len(self.download_content)),
                    "Content-Type": "application/octet-stream",
                    "Last-Modified": LAST_MODIFIED,
                },
            )
        if action == "get":
            return self._download(endpoint, request, fault)
        raise AssertionError(f"No response for {op}")

    def _download(self, endpoint: str, request: requests.Request, fault: Optional[Fault]) -> requests.Response:
        range_header = request.headers.get("Range")
        self.ranges[endpoint].append(range_header)
        data, status = self.download_content, 200
        if range_header:
            start_s, end_s = range_header[len("bytes=") :].split("-")
            start = int(start_s)
            end = int(end_s) if end_s else len(data) - 1
            data, status = data[start : end + 1], 206
        headers = {
            "Content-Length": str(len(data)),
            "Content-Type": "application/octet-stream",
            "Last-Modified": LAST_MODIFIED,
        }
        body = _BreakingBody(data, fault.n) if isinstance(fault, BreakAfter) else io.BytesIO(data)
        return requests_mock.create_response(request, status_code=status, headers=headers, body=body)


def _read_body(request: requests.Request) -> bytes:
    body = request.body
    if body is None:
        return b""
    if hasattr(body, "read"):
        return body.read()
    return body.encode() if isinstance(body, str) else bytes(body)


def _client(
    config: Config,
    storage_proxy: bool = False,
    endpoints_api: Optional[bool] = False,
    workspace_id: Optional[str] = None,
) -> WorkspaceClient:
    """endpoints_api=None keeps the flag's default."""
    config = config.copy()
    # Config stores what it is given as a string, so None would become "None".
    if workspace_id is not None:
        config.workspace_id = workspace_id
    config.experimental_files_ext_enable_storage_proxy = storage_proxy
    if endpoints_api is not None:
        config.experimental_files_ext_enable_endpoints_api = endpoints_api
    config._header_factory = lambda: {"Authorization": "Bearer workspace-token"}
    config.files_ext_multipart_upload_min_stream_size = PART_SIZE
    config.files_ext_parallel_download_min_file_size = PART_SIZE
    config.files_ext_parallel_download_default_part_size = PART_SIZE
    config.files_ext_client_download_streaming_chunk_size = 512
    return WorkspaceClient(config=config)


SOURCES = ["file", "seekable", "non-seekable"]


def _upload(
    w: WorkspaceClient, source: str, data: bytes, use_parallel: bool, tmp_path, overwrite: Optional[bool] = None
) -> None:
    if source == "file":
        local = tmp_path / "source.bin"
        local.write_bytes(data)
        w.files.upload_from(FILE_PATH, str(local), overwrite=overwrite, part_size=PART_SIZE, use_parallel=use_parallel)
        return
    stream = io.BytesIO(data) if source == "seekable" else NonSeekableBuffer(data)
    w.files.upload(FILE_PATH, stream, overwrite=overwrite, part_size=PART_SIZE, use_parallel=use_parallel)


def _run(server: FakeFilesServer, fn: Callable[[], object]) -> object:
    def handle(request: requests.Request) -> requests.Response:
        try:
            return server.handle(request)
        except AssertionError as e:
            server.violations.append(str(e))
            return requests_mock.create_response(request, status_code=400, json={"message": str(e)})

    try:
        with requests_mock.Mocker() as mock:
            mock.add_matcher(handle)
            return fn()
    finally:
        assert not server.violations, server.violations


LARGE = os.urandom(4 * PART_SIZE + 100)
SMALL = os.urandom(100)


# ======================== Scenario matrix (black box) ========================
#
# Every combination of the endpoint configuration, which of its endpoints are up, and the transfer input, checked
# only on what the caller sees: the file stored or downloaded, or the error raised. The outcome a scenario must have
# comes from the rules in expected_upload and expected_download, not from the client.


@dataclass(frozen=True)
class EndpointList:
    name: str
    # The endpoints a transfer can use, best first.
    endpoints: Tuple[str, ...]
    storage_proxy: bool = False
    # Served by GET /api/2.0/fs/endpoints; None leaves the client on its built-in order.
    plan: Optional[List[dict]] = None


ENDPOINT_LISTS = [
    EndpointList("built-in", ("presigned", "workspace")),
    # The storage-proxy flag is deprecated and has no effect.
    EndpointList("built-in with the storage-proxy flag", ("presigned", "workspace"), storage_proxy=True),
    EndpointList("server: proxy, presigned, workspace", ("proxy", "presigned", "workspace"), plan=DATA_PLANE),
    EndpointList("server: rig, presigned, workspace", ("rig", "presigned", "workspace"), plan=RIG_PLAN),
    EndpointList("server: presigned only", ("presigned",), plan=[OFFLOAD_ENTRY]),
]

# up: the endpoint works. down: every request to it fails, as when it can't be reached. rejects data: its probe and
# sessions answer, but every transfer fails. breaks mid-transfer: it takes the first part or sends the first bytes,
# then fails.
UP, DOWN, REJECTS, BREAKS = "up", "down", "rejects data", "breaks mid-transfer"

_DATA = {"empty": b"", "small": SMALL, "one part": os.urandom(PART_SIZE), "several parts": LARGE}
SIZES = {size: len(data) for size, data in _DATA.items()}
UPLOAD_MODES = ["sequential", "parallel"]
DOWNLOAD_MODES = ["stream", "to-file", "parallel"]

# What fails while an endpoint is down. For the workspace that is its Files API transfers: it still serves file
# metadata, opens presigned URL sessions and issues their URLs.
_DOWN_OPS = {
    "proxy": ["probe", "dp.initiate", "dp.part", "dp.complete", "dp.abort", "dp.single", "dp.get"],
    "presigned": ["offload.part", "offload.get"],
    "workspace": ["floor.single", "floor.get"],
    "rig": ["rig.initiate", "rig.part", "rig.complete", "rig.abort", "rig.single", "rig.get"],
}
# The fake's name for each endpoint that can come first in a list.
_FAKE_NAMES = {"proxy": "dp", "presigned": "offload", "rig": "rig"}

SUCCEEDS = "succeeds"


@dataclass(frozen=True)
class Scenario:
    transfer: str
    endpoint_list: EndpointList
    availability: Tuple[Tuple[str, str], ...]
    size: str
    mode: str
    source: Optional[str] = None

    def __str__(self) -> str:
        transfer_input = ", ".join(x for x in (self.size, self.source, self.mode) if x)
        states = ", ".join(f"{endpoint} {state}" for endpoint, state in self.availability)
        return f"{transfer_input} | {self.endpoint_list.name} | {states}"

    def faults(self) -> Dict[str, Callable[[int], Optional[Fault]]]:
        faults = {}
        for endpoint, state in self.availability:
            if state == DOWN:
                faults.update({op: always(requests.ConnectionError) for op in _DOWN_OPS[endpoint]})
            elif state == REJECTS:
                faults.update({f"{_FAKE_NAMES[endpoint]}.{op}": always(403) for op in ("part", "single", "get")})
            elif state == BREAKS and self.transfer == "upload":
                # The first part lands, every later one fails.
                faults[f"{_FAKE_NAMES[endpoint]}.part"] = lambda call: requests.ConnectionError if call > 1 else None
            elif state == BREAKS and self.mode == "parallel":
                # The first range lands, every later one fails.
                faults[f"{_FAKE_NAMES[endpoint]}.get"] = lambda call: requests.ConnectionError if call > 1 else None
            elif state == BREAKS:
                # The response is cut off after some bytes reached the caller, and the endpoint is down after that.
                faults[f"{_FAKE_NAMES[endpoint]}.get"] = lambda call: (
                    BreakAfter(3 * 512) if call == 1 else requests.ConnectionError
                )
        return faults


def _availabilities(endpoint_list: EndpointList) -> List[Tuple[Tuple[str, str], ...]]:
    # An upload falls back to the workspace when the list has nothing else and a download doesn't, so the workspace is
    # always on the axis.
    axis = endpoint_list.endpoints
    if "workspace" not in axis:
        axis += ("workspace",)
    combinations = [tuple(zip(axis, states)) for states in itertools.product([UP, DOWN], repeat=len(axis))]
    first, rest = axis[0], axis[1:]
    combinations.append(((first, BREAKS),) + tuple((endpoint, UP) for endpoint in rest))
    combinations += [
        ((first, REJECTS),) + tuple(zip(rest, states)) for states in itertools.product([UP, DOWN], repeat=len(rest))
    ]
    return combinations


def _scenarios(transfer: str, modes: List[str], sources: List[Optional[str]]) -> List[Scenario]:
    return [
        Scenario(transfer, endpoint_list, availability, size, mode, source)
        for endpoint_list in ENDPOINT_LISTS
        for availability in _availabilities(endpoint_list)
        for size in SIZES
        for source in sources
        for mode in modes
        # Only a transfer of several parts or chunks has data committed before a later failure.
        if size == "several parts" or BREAKS not in dict(availability).values()
    ]


UPLOAD_SCENARIOS = _scenarios("upload", UPLOAD_MODES, SOURCES)
DOWNLOAD_SCENARIOS = _scenarios("download", DOWNLOAD_MODES, [None])


def _walk_order(scenario: Scenario) -> List[str]:
    """The endpoints a transfer tries, in order. The built-in order is presigned URLs, then the workspace. A list from
    the server is used as it is."""
    endpoints = scenario.endpoint_list.endpoints
    if scenario.endpoint_list.plan is not None:
        # An upload with only presigned URLs listed gets the workspace after them, for small files.
        if "workspace" not in endpoints and scenario.transfer == "upload":
            return list(endpoints) + ["workspace"]
        return list(endpoints)
    return ["presigned", "workspace"]


# Retries that run out raise TimeoutError from the API client's retry budget, which covers the workspace, and
# RuntimeError from the bounded retries of transfers to other hosts.
def expected_upload(scenario: Scenario):
    """The outcome an upload has.

    - Endpoints are tried in order, ending with the workspace, which takes single-shot uploads only.
    - A file under one part is sent in a single shot, which presigned URLs can't take, so they are skipped.
    - A non-seekable stream's size is known only once it is read, so it is read up to one part first: a short one
      is sent in a single shot as above.
    - A failure before any data was committed moves the upload to the next endpoint; after a part has landed, a
      failure raises.
    - A stream of a part or more is replayed as the part read plus the unread rest, which can't be rewound, so the
      API client sends it once.
    """
    states = dict(scenario.availability)
    size = SIZES[scenario.size]
    non_seekable = scenario.source == "non-seekable"
    for endpoint in _walk_order(scenario):
        state = states[endpoint]
        if endpoint == "workspace":
            if state == UP:
                return SUCCEEDS
            return requests.ConnectionError if non_seekable and size >= PART_SIZE else TimeoutError
        if size < PART_SIZE and endpoint == "presigned":
            continue
        if state == UP:
            return SUCCEEDS
        if state == BREAKS:
            return RuntimeError
    raise AssertionError("every walk ends with the workspace")


def expected_download(scenario: Scenario):
    """The outcome a download has.

    - Endpoints are tried in order.
    - A failure before any bytes arrived moves the download to the next endpoint. When no endpoint could serve it,
      the last failure is raised.
    - After bytes arrived, the download stays on that endpoint. A stream resumes there and, if that fails too,
      raises its broken connection; a parallel download raises the failure of a later range.
    """
    states = dict(scenario.availability)
    for endpoint in _walk_order(scenario):
        state = states[endpoint]
        if state == UP:
            return SUCCEEDS
        if state == BREAKS:
            return RuntimeError if scenario.mode == "parallel" else requests.exceptions.ChunkedEncodingError
    if endpoint == "workspace":
        return TimeoutError
    # The last endpoint retries a dropped connection until its budget runs out, but not a rejected transfer.
    return PermissionDenied if state == REJECTS else RuntimeError


def _scenario_client(config: Config, scenario: Scenario, workspace_id: Optional[str]) -> WorkspaceClient:
    endpoint_list = scenario.endpoint_list
    return _client(
        config,
        storage_proxy=endpoint_list.storage_proxy,
        endpoints_api=endpoint_list.plan is not None,
        workspace_id=workspace_id,
    )


# A workspace host, or a unified (SPOG) host that a client reaches with its workspace ID. Every scenario has the same
# outcome on both.
HOSTS = {"workspace host": None, "unified host": SPOG_WORKSPACE_ID}


@pytest.mark.parametrize("host", HOSTS)
@pytest.mark.parametrize("scenario", UPLOAD_SCENARIOS, ids=str)
def test_upload_scenario(config, tmp_path, scenario, host):
    server = FakeFilesServer(scenario.faults(), scenario.endpoint_list.plan, HOSTS[host])
    w = _scenario_client(config, scenario, HOSTS[host])
    data = _DATA[scenario.size]
    expected = expected_upload(scenario)

    def upload():
        _upload(w, scenario.source, data, scenario.mode == "parallel", tmp_path)

    if expected == SUCCEEDS:
        _run(server, upload)
        assert server.stored_file() == data
    else:
        with pytest.raises(expected):
            _run(server, upload)
        assert server.stored_file() is None
    server.assert_credentials()
    assert "probe" not in server.calls and "scim" not in server.calls


def _download(w: WorkspaceClient) -> bytes:
    return w.files.download(FILE_PATH).contents.read()


def _skip_parallel_on_windows(use_parallel: bool) -> None:
    if use_parallel and platform.system() == "Windows":
        # FilesExt downloads sequentially on Windows, so the parallel rules don't apply there.
        pytest.skip("Skipping parallel download tests on Windows")


def _download_to(w: WorkspaceClient, use_parallel: bool, parallelism: Optional[int] = None) -> bytes:
    _skip_parallel_on_windows(use_parallel)
    # A new file, the usual destination.
    with TemporaryDirectory() as directory:
        destination = os.path.join(directory, "downloaded.bin")
        w.files.download_to(FILE_PATH, destination, use_parallel=use_parallel, parallelism=parallelism)
        with open(destination, "rb") as f:
            return f.read()


@pytest.mark.parametrize("host", HOSTS)
@pytest.mark.parametrize("scenario", DOWNLOAD_SCENARIOS, ids=str)
def test_download_scenario(config, scenario, host):
    server = FakeFilesServer(scenario.faults(), scenario.endpoint_list.plan, HOSTS[host])
    server.download_content = _DATA[scenario.size]
    w = _scenario_client(config, scenario, HOSTS[host])
    download = {
        "stream": lambda: _download(w),
        "to-file": lambda: _download_to(w, use_parallel=False),
        "parallel": lambda: _download_to(w, use_parallel=True),
    }[scenario.mode]
    expected = expected_download(scenario)

    if expected == SUCCEEDS:
        assert _run(server, download) == server.download_content
    else:
        with pytest.raises(expected):
            _run(server, download)
    server.assert_credentials()
    assert "probe" not in server.calls and "scim" not in server.calls


# ======================== Uploads before commit ========================


def test_upload_retries_a_transient_failure_once_before_moving_to_the_workspace(config, tmp_path):
    # The workspace takes single-shot uploads only, so one dropped connection must not send a large file there.
    server = FakeFilesServer({"offload.initiate": lambda call: requests.ConnectionError if call == 1 else None})
    w = _client(config, storage_proxy=False)

    _run(server, lambda: _upload(w, "file", LARGE, False, tmp_path))

    assert server.stored_file() == LARGE
    assert server.counts["offload.initiate"] == 2
    assert "floor.single" not in server.calls


def test_upload_over_the_workspace_limit_stays_on_presigned_urls(config, tmp_path, monkeypatch):
    monkeypatch.setattr(files_mixin, "_WORKSPACE_MAX_SINGLE_SHOT_SIZE", len(LARGE) - 1)
    server = FakeFilesServer({"offload.initiate": always(503)})
    w = _client(config, storage_proxy=False)

    # Presigned URLs are the only endpoint left, so their own failure is raised, not a too-large single shot.
    with pytest.raises(TimeoutError):
        _run(server, lambda: _upload(w, "file", LARGE, False, tmp_path))
    assert "floor.single" not in server.calls


def test_upload_over_the_workspace_limit_without_multipart_endpoints_fails_before_sending(
    config, tmp_path, monkeypatch
):
    monkeypatch.setattr(files_mixin, "_WORKSPACE_MAX_SINGLE_SHOT_SIZE", len(LARGE) - 1)
    server = FakeFilesServer()
    w = _client(config, storage_proxy=False)
    workspace_only = [e for e in w.files._default_endpoints() if not e.multipart_upload_supported]
    monkeypatch.setattr(w.files, "_resolve_endpoints", lambda: list(workspace_only))

    with pytest.raises(ValueError, match="at most 5 GiB"):
        _run(server, lambda: _upload(w, "file", LARGE, False, tmp_path))
    assert server.calls == []


# ======================== download_to onto an existing destination ========================


def _symlink_or_skip(target, link) -> None:
    try:
        os.symlink(target, link)
    except (OSError, NotImplementedError) as e:
        # Windows needs Developer Mode or admin rights to create symlinks.
        pytest.skip(f"Cannot create symlinks here: {e}")


def _download_onto(config: Config, destination, use_parallel: bool, server: Optional[FakeFilesServer] = None):
    _skip_parallel_on_windows(use_parallel)
    server = server or FakeFilesServer()
    server.download_content = LARGE
    w = _client(config, storage_proxy=False)
    _run(server, lambda: w.files.download_to(FILE_PATH, str(destination), use_parallel=use_parallel))
    return server


@pytest.mark.parametrize("use_parallel", [False, True], ids=["sequential", "parallel"])
def test_download_to_an_existing_file_writes_it_in_place(config, tmp_path, use_parallel):
    destination = tmp_path / "out.bin"
    destination.write_bytes(b"old content")
    link = tmp_path / "link.bin"
    os.link(destination, link)
    if platform.system() != "Windows":
        os.chmod(destination, 0o600)

    _download_onto(config, destination, use_parallel)

    assert destination.read_bytes() == LARGE
    # The same file was written: another link to it sees the new content, and nothing else is left behind.
    assert link.read_bytes() == LARGE
    assert sorted(p.name for p in tmp_path.iterdir()) == ["link.bin", "out.bin"]
    if platform.system() != "Windows":
        assert os.stat(destination).st_mode & 0o777 == 0o600


@pytest.mark.parametrize("use_parallel", [False, True], ids=["sequential", "parallel"])
def test_download_to_a_symlink_writes_through_it(config, tmp_path, use_parallel):
    target = tmp_path / "target.bin"
    target.write_bytes(b"old content")
    link = tmp_path / "link.bin"
    _symlink_or_skip(target, link)

    _download_onto(config, link, use_parallel)

    assert link.is_symlink()
    assert target.read_bytes() == LARGE


def test_download_to_a_broken_symlink_creates_its_target(config, tmp_path):
    target = tmp_path / "target.bin"
    link = tmp_path / "link.bin"
    _symlink_or_skip(target, link)

    _download_onto(config, link, use_parallel=False)

    assert link.is_symlink()
    assert target.read_bytes() == LARGE


@pytest.mark.skipif(not hasattr(os, "mkfifo"), reason="needs named pipes")
def test_download_to_a_pipe_is_sequential(config, tmp_path):
    pipe = tmp_path / "pipe"
    os.mkfifo(pipe)
    received = []
    reader = Thread(target=lambda: received.append(open(pipe, "rb").read()), daemon=True)
    reader.start()

    server = _download_onto(config, pipe, use_parallel=True)
    reader.join(10)

    assert received == [LARGE]
    assert all(r is None for ranges in server.ranges.values() for r in ranges), dict(server.ranges)


def test_download_to_an_existing_file_that_fails_before_any_data_leaves_it_as_it_was(config, tmp_path):
    destination = tmp_path / "out.bin"
    destination.write_bytes(b"old content")
    server = FakeFilesServer({"offload.get": always(403), "floor.get": always(403)})

    with pytest.raises(Exception):
        _download_onto(config, destination, use_parallel=False, server=server)

    assert destination.read_bytes() == b"old content"
    assert sorted(p.name for p in tmp_path.iterdir()) == ["out.bin"]


@pytest.mark.parametrize("storage_proxy", [False, True], ids=["workspace", "storage proxy"])
@pytest.mark.parametrize("source", SOURCES)
def test_an_empty_upload_is_sent_with_a_content_length(config, tmp_path, source, storage_proxy):
    server = FakeFilesServer()
    w = _client(config, storage_proxy=storage_proxy)

    _run(server, lambda: _upload(w, source, b"", False, tmp_path))

    singles = [op for op in server.calls if op.endswith(".single")]
    assert singles, server.calls
    for op in singles:
        for headers in server.request_headers[op]:
            assert headers.get("Content-Length") == "0", (op, headers)
            assert "Transfer-Encoding" not in headers, (op, headers)
    assert server.stored_file() == b""


@pytest.mark.parametrize("source", ["file", "seekable"])
def test_storage_proxy_single_shot_onto_an_existing_file_is_already_exists(config, tmp_path, source):
    server = FakeFilesServer({"dp.single": always(412)}, DATA_PLANE, SPOG_WORKSPACE_ID)
    w = _client(config, endpoints_api=True, workspace_id=SPOG_WORKSPACE_ID)

    with pytest.raises(AlreadyExists):
        _run(server, lambda: _upload(w, source, SMALL, False, tmp_path, overwrite=False))

    # The conflict is the caller's, so the upload does not move on to the workspace.
    assert "floor.single" not in server.calls


# ======================== Workspace ID on unified hosts ========================


@dataclass(frozen=True)
class WorkspaceIdCase:
    name: str
    plan: Optional[List[dict]]
    faults: Dict[str, Callable[[int], Optional[Fault]]]
    transfer: str
    workspace_id: Optional[str]
    # Every operation the transfer sends to a Databricks host, then every one it sends to cloud storage.
    databricks_ops: Tuple[str, ...]
    cloud_ops: Tuple[str, ...] = ()

    def __str__(self) -> str:
        return self.name


_WORKSPACE_ID_CASES = [
    WorkspaceIdCase(
        "presigned download",
        None,
        {},
        "download",
        SPOG_WORKSPACE_ID,
        ("endpoints", "offload.download-url"),
        ("offload.get",),
    ),
    WorkspaceIdCase(
        "presigned download that falls back to the workspace",
        None,
        {"offload.get": always(403)},
        "download",
        SPOG_WORKSPACE_ID,
        ("endpoints", "offload.download-url", "floor.get"),
        ("offload.get",),
    ),
    WorkspaceIdCase(
        "parallel download",
        None,
        {},
        "parallel download",
        SPOG_WORKSPACE_ID,
        ("endpoints", "workspace.head", "offload.download-url"),
        ("offload.get",),
    ),
    WorkspaceIdCase(
        "presigned multipart upload",
        None,
        {},
        "large upload",
        SPOG_WORKSPACE_ID,
        ("endpoints", "offload.initiate", "offload.part-urls", "offload.complete"),
        ("offload.part",),
    ),
    WorkspaceIdCase(
        "presigned multipart upload aborted, then single shot on the workspace",
        None,
        {"offload.part": always(403)},
        "large upload",
        SPOG_WORKSPACE_ID,
        ("endpoints", "offload.initiate", "offload.part-urls", "offload.abort", "floor.single"),
        ("offload.part",),
    ),
    WorkspaceIdCase(
        "storage proxy download",
        DATA_PLANE,
        {},
        "download",
        SPOG_WORKSPACE_ID,
        ("endpoints", "dp.get"),
    ),
    WorkspaceIdCase(
        "storage proxy single shot upload",
        DATA_PLANE,
        {},
        "small upload",
        SPOG_WORKSPACE_ID,
        ("endpoints", "dp.single"),
    ),
    WorkspaceIdCase(
        "storage proxy multipart upload",
        DATA_PLANE,
        {},
        "large upload",
        SPOG_WORKSPACE_ID,
        ("endpoints", "dp.initiate", "dp.part", "dp.complete"),
    ),
    WorkspaceIdCase(
        "storage proxy multipart upload aborted, then presigned",
        DATA_PLANE,
        {"dp.part": always(403)},
        "large upload",
        SPOG_WORKSPACE_ID,
        (
            "endpoints",
            "dp.initiate",
            "dp.part",
            "dp.abort",
            "offload.initiate",
            "offload.part-urls",
            "offload.complete",
        ),
        ("offload.part",),
    ),
    WorkspaceIdCase(
        "Files API 3.0 download",
        RIG_PLAN,
        {},
        "download",
        SPOG_WORKSPACE_ID,
        ("endpoints", "rig.get"),
    ),
    WorkspaceIdCase(
        "Files API 3.0 single shot upload",
        RIG_PLAN,
        {},
        "small upload",
        SPOG_WORKSPACE_ID,
        ("endpoints", "rig.single"),
    ),
    WorkspaceIdCase(
        "Files API 3.0 multipart upload",
        RIG_PLAN,
        {},
        "large upload",
        SPOG_WORKSPACE_ID,
        ("endpoints", "rig.initiate", "rig.part", "rig.complete"),
    ),
    WorkspaceIdCase(
        "Files API 3.0 multipart upload aborted, then presigned",
        RIG_PLAN,
        {"rig.part": always(403)},
        "large upload",
        SPOG_WORKSPACE_ID,
        (
            "endpoints",
            "rig.initiate",
            "rig.part",
            "rig.abort",
            "offload.initiate",
            "offload.part-urls",
            "offload.complete",
        ),
        ("offload.part",),
    ),
    WorkspaceIdCase(
        "no workspace ID: presigned multipart upload aborted, then single shot on the workspace",
        None,
        {"offload.part": always(403)},
        "large upload",
        None,
        ("endpoints", "offload.initiate", "offload.part-urls", "offload.abort", "floor.single"),
        ("offload.part",),
    ),
    WorkspaceIdCase(
        "no workspace ID: storage proxy multipart upload aborted, then presigned",
        DATA_PLANE,
        {"dp.part": always(403)},
        "large upload",
        None,
        (
            "endpoints",
            "dp.initiate",
            "dp.part",
            "dp.abort",
            "offload.initiate",
            "offload.part-urls",
            "offload.complete",
        ),
        ("offload.part",),
    ),
    WorkspaceIdCase(
        "empty workspace ID: Files API 3.0 download",
        RIG_PLAN,
        {},
        "download",
        "",
        ("endpoints", "rig.get"),
    ),
]

# Every operation FakeFilesServer names on a Databricks host, except the deprecated storage proxy probe and the SCIM
# lookup that transfers no longer send.
_EVERY_DATABRICKS_OP = {
    "endpoints",
    "workspace.head",
    "offload.initiate",
    "offload.part-urls",
    "offload.complete",
    "offload.abort",
    "offload.download-url",
    "floor.single",
    "floor.get",
    "dp.initiate",
    "dp.part",
    "dp.complete",
    "dp.abort",
    "dp.single",
    "dp.get",
    "rig.initiate",
    "rig.part",
    "rig.complete",
    "rig.abort",
    "rig.single",
    "rig.get",
}


def _run_transfer(w: WorkspaceClient, transfer: str, tmp_path) -> None:
    if transfer == "download":
        assert _download(w) == LARGE
    elif transfer == "parallel download":
        assert _download_to(w, use_parallel=True) == LARGE
    elif transfer == "small upload":
        _upload(w, "file", SMALL, False, tmp_path)
    elif transfer == "large upload":
        _upload(w, "file", LARGE, False, tmp_path)
    else:
        raise AssertionError(f"unknown transfer {transfer}")


@pytest.mark.parametrize("case", _WORKSPACE_ID_CASES, ids=str)
def test_workspace_id_header_on_every_request(config, tmp_path, case):
    if case.transfer == "parallel download":
        _skip_parallel_on_windows(True)
    # The server expects no header when the client's workspace ID is "": no workspace has that ID.
    server = FakeFilesServer(case.faults, case.plan, case.workspace_id or None)
    server.download_content = LARGE
    w = _client(config, endpoints_api=True, workspace_id=case.workspace_id)

    _run(server, lambda: _run_transfer(w, case.transfer, tmp_path))

    sent = {
        op: {headers.get(WORKSPACE_ID_HEADER) for headers in server.request_headers[op]}
        for op in server.request_headers
    }
    expected = {op: {case.workspace_id or None} for op in case.databricks_ops}
    expected.update({op: {None} for op in case.cloud_ops})
    assert sent == expected


def test_workspace_id_cases_cover_every_databricks_request():
    covered = set()
    for case in _WORKSPACE_ID_CASES:
        if case.workspace_id:
            covered.update(case.databricks_ops)
    assert covered == _EVERY_DATABRICKS_OP


# ======================== Files API 3.0 (white box) ========================


def _download_server(faults=None, plan=None) -> FakeFilesServer:
    server = FakeFilesServer(faults, plan)
    server.download_content = LARGE
    return server


@pytest.mark.parametrize("use_parallel", [False, True], ids=["sequential", "parallel"])
@pytest.mark.parametrize("source", SOURCES)
def test_rig_upload_uses_the_files_api_3_protocol(config, tmp_path, source, use_parallel):
    server = FakeFilesServer(plan=RIG_PLAN)
    w = _client(config, endpoints_api=True)

    _run(server, lambda: _upload(w, source, LARGE, use_parallel, tmp_path))

    assert server.endpoints_touched() == ["rig"]
    assert server.ops("rig") == ["rig.initiate"] + ["rig.part"] * 5 + ["rig.complete"]
    assert server.stored == {"rig": LARGE}
    server.assert_credentials()


@pytest.mark.parametrize("source", ["file", "seekable"])
def test_rig_small_upload_uses_single_shot(config, tmp_path, source):
    server = FakeFilesServer(plan=RIG_PLAN)
    w = _client(config, endpoints_api=True)

    _run(server, lambda: _upload(w, source, SMALL, False, tmp_path))

    assert server.calls == ["endpoints", "rig.single"]
    assert server.stored == {"rig": SMALL}
    server.assert_credentials()


@pytest.mark.parametrize("use_parallel", [False, True], ids=["sequential", "parallel"])
@pytest.mark.parametrize("source", SOURCES)
def test_rig_first_part_failure_aborts_on_rig_and_moves_to_presigned(config, tmp_path, source, use_parallel):
    server = FakeFilesServer({"rig.part": always(403)}, RIG_PLAN)
    w = _client(config, endpoints_api=True)

    _run(server, lambda: _upload(w, source, LARGE, use_parallel, tmp_path))

    assert server.endpoints_touched() == ["rig", "offload"]
    assert server.counts["rig.part"] == 1
    assert server.aborted == {"rig"}
    assert server.stored == {"offload": LARGE}
    server.assert_credentials()


@pytest.mark.parametrize("use_parallel", [False, True], ids=["sequential", "parallel"])
@pytest.mark.parametrize("source", SOURCES)
def test_rig_later_part_failure_raises_without_walking(config, tmp_path, source, use_parallel):
    server = FakeFilesServer({"rig.part": on_calls(500, 2)}, RIG_PLAN)
    w = _client(config, endpoints_api=True)

    with pytest.raises(InternalError):
        _run(server, lambda: _upload(w, source, LARGE, use_parallel, tmp_path))

    assert server.endpoints_touched() == ["rig"]
    assert server.aborted == {"rig"}
    assert server.stored == {}


@pytest.mark.parametrize("source", ["file", "seekable"])
def test_rig_single_shot_onto_an_existing_file_is_already_exists(config, tmp_path, source):
    server = FakeFilesServer({"rig.single": always(409)}, RIG_PLAN)
    w = _client(config, endpoints_api=True)

    with pytest.raises(AlreadyExists):
        _run(server, lambda: _upload(w, source, SMALL, False, tmp_path, overwrite=False))

    assert server.endpoints_touched() == ["rig"]
    assert parse_qs(urlparse(server.urls["rig.single"][0]).query) == {"overwrite": ["false"]}


@pytest.mark.parametrize("use_parallel", [False, True], ids=["sequential", "parallel"])
@pytest.mark.parametrize("source", SOURCES)
def test_rig_complete_onto_an_existing_file_is_already_exists(config, tmp_path, source, use_parallel):
    server = FakeFilesServer({"rig.complete": always(409)}, RIG_PLAN)
    w = _client(config, endpoints_api=True)

    with pytest.raises(AlreadyExists):
        _run(server, lambda: _upload(w, source, LARGE, use_parallel, tmp_path, overwrite=False))

    # The parts landed, so the upload stays on RIG and aborts there.
    assert server.endpoints_touched() == ["rig"]
    assert server.aborted == {"rig"}


def test_rig_initiate_failure_moves_to_presigned(config, tmp_path):
    server = FakeFilesServer({"rig.initiate": always(500)}, RIG_PLAN)
    w = _client(config, endpoints_api=True)

    _run(server, lambda: _upload(w, "file", LARGE, False, tmp_path))

    assert server.endpoints_touched() == ["rig", "offload"]
    assert server.stored == {"offload": LARGE}


def test_rig_parts_are_capped_at_the_files_api_3_part_size_limit(config, tmp_path, monkeypatch):
    monkeypatch.setattr(files_mixin, "_FILES_API_V3_MAX_PART_SIZE", PART_SIZE)
    server = FakeFilesServer(plan=RIG_PLAN)
    w = _client(config, endpoints_api=True)
    local = tmp_path / "source.bin"
    local.write_bytes(LARGE)

    _run(server, lambda: w.files.upload_from(FILE_PATH, str(local), part_size=2 * PART_SIZE, use_parallel=False))

    assert server.stored == {"rig": LARGE}
    assert max(len(part) for part in server.parts["rig"].values()) == PART_SIZE


@pytest.mark.parametrize("download", ["stream", "to-file"])
def test_rig_download(config, download):
    server = _download_server(plan=RIG_PLAN)
    w = _client(config, endpoints_api=True)
    result = {}

    _run(server, lambda: result.update(data=_download(w) if download == "stream" else _download_to(w, False)))

    assert result["data"] == LARGE
    assert server.endpoints_touched() == ["rig"]
    server.assert_credentials()


def test_rig_parallel_download_uses_rig_for_every_range(config):
    server = _download_server(plan=RIG_PLAN)
    w = _client(config, endpoints_api=True)
    result = {}

    _run(server, lambda: result.update(data=_download_to(w, True, parallelism=2)))

    assert result["data"] == LARGE
    assert server.endpoints_touched() == ["rig"]
    assert len(server.ranges["rig"]) == 5
    server.assert_credentials()


@pytest.mark.parametrize("download", ["stream", "to-file", "parallel"])
def test_rig_download_failure_before_any_bytes_moves_to_presigned(config, download):
    server = _download_server({"rig.get": always(500)}, RIG_PLAN)
    w = _client(config, endpoints_api=True)
    result = {}

    def run():
        if download == "stream":
            result.update(data=_download(w))
        else:
            result.update(data=_download_to(w, download == "parallel", parallelism=2))

    _run(server, run)

    assert result["data"] == LARGE
    assert server.endpoints_touched() == ["rig", "offload"]
    server.assert_credentials()


def test_rig_download_reopens_on_rig_after_a_dropped_connection(config):
    server = _download_server({"rig.get": on_calls(BreakAfter(3 * 512), 1)}, RIG_PLAN)
    w = _client(config, endpoints_api=True)
    result = {}

    _run(server, lambda: result.update(data=_download(w)))

    assert result["data"] == LARGE
    assert server.endpoints_touched() == ["rig"]
    assert server.counts["rig.get"] == 2


# ======================== Endpoints API: the workspace's list (white box) ========================


@pytest.mark.parametrize("source", SOURCES)
def test_upload_follows_the_workspace_list(config, tmp_path, source):
    server = FakeFilesServer({"dp.part": always(403)}, DATA_PLANE)
    w = _client(config, storage_proxy=False, endpoints_api=True)

    _run(server, lambda: _upload(w, source, LARGE, False, tmp_path))

    assert server.endpoints_touched() == ["dp", "offload"]
    assert server.stored == {"offload": LARGE}
    server.assert_credentials()


def test_transfers_follow_the_workspace_list_by_default(config, tmp_path):
    server = FakeFilesServer(plan=RIG_PLAN)
    w = _client(config, storage_proxy=False, endpoints_api=None)

    _run(server, lambda: _upload(w, "file", LARGE, False, tmp_path))

    assert server.endpoints_touched() == ["rig"]
    assert server.stored == {"rig": LARGE}


def test_server_list_takes_precedence_over_the_storage_proxy_probe(config, tmp_path):
    server = FakeFilesServer(plan=[OFFLOAD_ENTRY, FLOOR_ENTRY])
    w = _client(config, storage_proxy=True, endpoints_api=True)

    _run(server, lambda: _upload(w, "file", LARGE, False, tmp_path))

    assert "scim" not in server.calls and "probe" not in server.calls
    assert server.endpoints_touched() == ["offload"]


@pytest.mark.parametrize("storage_proxy", [False, True], ids=["default", "storage-proxy-flag"])
def test_unusable_endpoints_api_uses_the_built_in_order(config, tmp_path, storage_proxy):
    server = FakeFilesServer()
    w = _client(config, storage_proxy=storage_proxy, endpoints_api=True)

    _run(server, lambda: _upload(w, "file", LARGE, False, tmp_path))

    assert server.calls[0] == "endpoints"
    assert "probe" not in server.calls
    assert server.endpoints_touched() == ["offload"]


def test_endpoints_are_resolved_once_per_client(config, tmp_path):
    server = _download_server(plan=DATA_PLANE)
    w = _client(config, storage_proxy=False, endpoints_api=True)

    def transfers():
        _upload(w, "file", LARGE, False, tmp_path)
        _upload(w, "seekable", SMALL, False, tmp_path)
        _download(w)

    _run(server, transfers)

    assert server.counts["endpoints"] == 1


def test_endpoints_are_asked_again_once_the_ttl_passes(config):
    server = _download_server(plan=DATA_PLANE)
    w = _client(config, endpoints_api=True)
    ttl = files_mixin.FilesExt._ENDPOINTS_CACHE_TTL_SECONDS

    _run(server, lambda: _download(w))
    server.plan = RIG_PLAN
    config.clock.sleep(ttl - 1)
    _run(server, lambda: _download(w))
    assert server.counts["endpoints"] == 1
    assert "rig.get" not in server.calls

    config.clock.sleep(1)
    _run(server, lambda: _download(w))

    assert server.counts["endpoints"] == 2
    assert server.counts["rig.get"] == 1


def test_a_failed_answer_is_kept_for_the_failure_ttl(config):
    # The workspace does not serve the endpoints API yet, so the client uses the built-in order.
    server = _download_server()
    w = _client(config, endpoints_api=True)
    failure_ttl = files_mixin.FilesExt._ENDPOINTS_FAILURE_CACHE_TTL_SECONDS

    _run(server, lambda: _download(w))
    server.plan = RIG_PLAN
    config.clock.sleep(failure_ttl - 1)
    _run(server, lambda: _download(w))
    assert server.counts["endpoints"] == 1
    assert server.endpoints_touched() == ["offload"]

    config.clock.sleep(1)
    _run(server, lambda: _download(w))

    assert server.counts["endpoints"] == 2
    assert server.endpoints_touched() == ["offload", "rig"]


@pytest.mark.parametrize(
    "fault", [503, 429, requests.exceptions.ConnectionError], ids=["503", "429", "connection-error"]
)
def test_a_transient_refresh_failure_keeps_the_servers_list(config, fault):
    server = _download_server(plan=RIG_PLAN)
    w = _client(config, endpoints_api=True)
    ttl = files_mixin.FilesExt._ENDPOINTS_CACHE_TTL_SECONDS

    _run(server, lambda: _download(w))
    server.faults["endpoints"] = on_calls(fault, 2)
    config.clock.sleep(ttl)
    _run(server, lambda: _download(w))
    # The blip did not move the client off RIG.
    assert server.counts["endpoints"] == 2
    assert server.endpoints_touched() == ["rig"]

    # It asks again after the failure TTL, not the full TTL.
    server.plan = DATA_PLANE
    config.clock.sleep(files_mixin.FilesExt._ENDPOINTS_FAILURE_CACHE_TTL_SECONDS)
    _run(server, lambda: _download(w))

    assert server.counts["endpoints"] == 3
    assert server.endpoints_touched() == ["rig", "dp"]


def test_a_list_kept_through_failing_refreshes_expires_at_the_stale_limit(config):
    server = _download_server(plan=RIG_PLAN)
    w = _client(config, endpoints_api=True)
    ext = files_mixin.FilesExt

    _run(server, lambda: _download(w))
    # Discovery breaks for good with an error that looks transient.
    server.faults["endpoints"] = always(503)
    config.clock.sleep(ext._ENDPOINTS_CACHE_TTL_SECONDS)
    while config.clock.time() + ext._ENDPOINTS_FAILURE_CACHE_TTL_SECONDS < ext._ENDPOINTS_MAX_STALE_SECONDS:
        _run(server, lambda: _download(w))
        assert server.endpoints_touched() == ["rig"]
        config.clock.sleep(ext._ENDPOINTS_FAILURE_CACHE_TTL_SECONDS)
    config.clock.sleep(ext._ENDPOINTS_FAILURE_CACHE_TTL_SECONDS)
    _run(server, lambda: _download(w))

    assert server.endpoints_touched() == ["rig", "offload"]


def test_a_failing_refresh_just_before_the_stale_limit_keeps_the_list_only_until_the_limit(config):
    server = _download_server(plan=RIG_PLAN)
    w = _client(config, endpoints_api=True)
    ext = files_mixin.FilesExt

    _run(server, lambda: _download(w))
    server.faults["endpoints"] = always(503)
    # A refresh one minute before the limit fails and keeps the list, but only until the limit, not a failure TTL more.
    config.clock.sleep(ext._ENDPOINTS_MAX_STALE_SECONDS - 60)
    _run(server, lambda: _download(w))
    assert server.endpoints_touched() == ["rig"]
    config.clock.sleep(60)
    _run(server, lambda: _download(w))

    assert server.endpoints_touched() == ["rig", "offload"]


def test_transfers_drop_a_list_past_the_stale_limit_while_another_thread_asks_again(config, monkeypatch):
    server = _download_server(plan=RIG_PLAN)
    w = _client(config, endpoints_api=True)
    asking = Event()
    release = Event()
    fetch = w.files._fetch_endpoints
    calls = []

    # Holds the second ask, standing in for a refresh stuck in authentication before its request timeout applies.
    def fetch_blocking_the_second_ask():
        calls.append(None)
        if len(calls) == 2:
            asking.set()
            assert release.wait(10), "the test never released the second ask"
        return fetch()

    monkeypatch.setattr(w.files, "_fetch_endpoints", fetch_blocking_the_second_ask)
    results = []

    def run():
        results.append(_download(w))
        config.clock.sleep(files_mixin.FilesExt._ENDPOINTS_MAX_STALE_SECONDS)
        asker = Thread(target=lambda: results.append(_download(w)))
        asker.start()
        try:
            assert asking.wait(10), "the expired list was not asked again"
            before = server.counts["rig.get"]
            results.append(_download(w))
            # The list is past the stale limit, so this transfer used the built-in order, not the stale RIG list.
            assert server.counts["rig.get"] == before
        finally:
            release.set()
            asker.join()

    _run(server, run)

    assert results == [LARGE, LARGE, LARGE]
    assert server.counts["offload.get"] >= 1


def test_discovery_does_not_use_the_transfer_sessions(config, monkeypatch):
    # Their pools block while transfers hold every connection, which would stall a refresh before its timeout starts.
    server = _download_server(plan=RIG_PLAN)
    w = _client(config, endpoints_api=True)
    cloud_session = w.files._cloud_provider_session()
    send = cloud_session.request

    def no_discovery(method, url, **kwargs):
        assert files_mixin.FilesExt._ENDPOINTS_API_PATH not in url, "discovery went through a transfer session"
        return send(method, url, **kwargs)

    monkeypatch.setattr(cloud_session, "request", no_discovery)
    monkeypatch.setattr(w.files._authenticated_session(), "request", no_discovery)

    _run(server, lambda: _download(w))

    assert server.counts["endpoints"] == 1
    assert w.files._discovery_session() not in (cloud_session, w.files._authenticated_session())


@pytest.mark.parametrize("status", [403, 404])
def test_discovery_turned_off_moves_the_client_to_the_built_in_order(config, status):
    # How the server rolls discovery back: the endpoints API answers 403 (or 404 where it is not served).
    server = _download_server(plan=RIG_PLAN)
    w = _client(config, endpoints_api=True)

    _run(server, lambda: _download(w))
    server.faults["endpoints"] = always(status)
    config.clock.sleep(files_mixin.FilesExt._ENDPOINTS_CACHE_TTL_SECONDS)
    _run(server, lambda: _download(w))

    assert server.endpoints_touched() == ["rig", "offload"]


def test_transfers_keep_the_expired_list_while_another_thread_asks_again(config, monkeypatch):
    server = _download_server(plan=DATA_PLANE)
    w = _client(config, endpoints_api=True)
    asking = Event()
    release = Event()
    fetch = w.files._fetch_endpoints
    calls = []

    # Blocks the second ask before it is sent: requests_mock serializes requests, so blocking inside the fake server
    # would also block the transfer this test runs alongside it.
    def fetch_blocking_the_second_ask():
        calls.append(None)
        if len(calls) == 2:
            asking.set()
            assert release.wait(10), "the test never released the second ask"
        return fetch()

    monkeypatch.setattr(w.files, "_fetch_endpoints", fetch_blocking_the_second_ask)
    results = []

    def run():
        results.append(_download(w))
        config.clock.sleep(files_mixin.FilesExt._ENDPOINTS_CACHE_TTL_SECONDS)
        server.plan = RIG_PLAN
        asker = Thread(target=lambda: results.append(_download(w)))
        asker.start()
        try:
            assert asking.wait(10), "the expired list was not asked again"
            # The asking thread holds the refresh, so this transfer neither asks nor waits for it.
            results.append(_download(w))
        finally:
            release.set()
            asker.join()

    _run(server, run)

    assert results == [LARGE, LARGE, LARGE]
    assert len(calls) == 2
    # The transfer that ran during the ask used the expired list; the asking one used the new list.
    assert server.counts["dp.get"] == 2
    assert server.counts["rig.get"] == 1


# ======================== Skipping an endpoint that keeps failing (white box) ========================


def _download_n(w: WorkspaceClient, n: int) -> None:
    for _ in range(n):
        assert _download(w) == LARGE


@pytest.mark.parametrize("download", ["stream", "to-file", "parallel"])
def test_an_endpoint_that_keeps_failing_is_skipped_then_probed(config, download, caplog):
    server = _download_server({"dp.get": always(500)}, DATA_PLANE)
    w = _client(config, endpoints_api=True)
    skip_after = files_mixin.FilesExt._ENDPOINT_SKIP_AFTER_FAILURES
    cool_off = files_mixin.FilesExt._ENDPOINT_SKIP_INITIAL_SECONDS

    def tries_the_storage_proxy() -> bool:
        """Runs one download, which must complete, and tells whether it tried the storage proxy."""
        before = server.counts["dp.get"]
        result = {}
        if download == "stream":
            _run(server, lambda: result.update(data=_download(w)))
        else:
            _run(server, lambda: result.update(data=_download_to(w, download == "parallel", parallelism=2)))
        assert result["data"] == LARGE
        return server.counts["dp.get"] > before

    with caplog.at_level(logging.WARNING, logger="databricks.sdk.mixins.files_utils"):
        tried = [tries_the_storage_proxy() for _ in range(skip_after + 2)]
    assert tried == [True] * skip_after + [False] * 2
    assert [r.levelname for r in caplog.records if "skipping it" in r.message] == ["WARNING"]

    # After the cool-off, one transfer probes the storage proxy. It still fails, so the next transfer skips it.
    config.clock.sleep(cool_off)
    assert [tries_the_storage_proxy() for _ in range(2)] == [True, False]

    # The failed probe doubled the cool-off.
    config.clock.sleep(cool_off)
    assert not tries_the_storage_proxy()
    config.clock.sleep(cool_off)
    server.faults.pop("dp.get")
    # The probe succeeds, so every later transfer uses the storage proxy and nothing else.
    offload_before = server.counts["offload.get"]
    assert [tries_the_storage_proxy() for _ in range(3)] == [True] * 3
    assert server.counts["offload.get"] == offload_before


def test_an_endpoint_is_not_skipped_when_every_endpoint_fails(config):
    # A missing file fails everywhere: the request is at fault, not the endpoints.
    server = _download_server({"dp.get": always(404), "offload.download-url": always(404), "floor.get": always(404)})
    server.plan = DATA_PLANE
    w = _client(config, endpoints_api=True)
    n = files_mixin.FilesExt._ENDPOINT_SKIP_AFTER_FAILURES + 2

    for _ in range(n):
        with pytest.raises(NotFound):
            _run(server, lambda: _download(w))

    assert server.counts["dp.get"] == n
    assert server.counts["offload.download-url"] == n


def test_an_endpoint_is_not_skipped_for_failures_that_are_retried(config):
    # A throttled or unavailable endpoint may recover on its own, so it keeps getting the first attempt.
    server = _download_server({"dp.get": always(503)}, DATA_PLANE)
    w = _client(config, endpoints_api=True)
    n = files_mixin.FilesExt._ENDPOINT_SKIP_AFTER_FAILURES + 2

    _run(server, lambda: _download_n(w, n))

    assert server.counts["dp.get"] >= n
    assert server.counts["offload.get"] == n


def test_a_success_clears_the_failure_count(config):
    skip_after = files_mixin.FilesExt._ENDPOINT_SKIP_AFTER_FAILURES
    # Fails every transfer but one in the middle, so the failures in a row never reach the threshold.
    failing = [*range(1, skip_after), *range(skip_after + 1, 2 * skip_after)]
    server = _download_server({"dp.get": on_calls(500, *failing)}, DATA_PLANE)
    w = _client(config, endpoints_api=True)

    _run(server, lambda: _download_n(w, 2 * skip_after))

    assert server.counts["dp.get"] == 2 * skip_after


def test_skipping_can_be_turned_off(config, monkeypatch):
    server = _download_server({"dp.get": always(500)}, DATA_PLANE)
    monkeypatch.setattr(files_mixin.FilesExt, "_ENDPOINT_SKIP_AFTER_FAILURES", 0)
    w = _client(config, endpoints_api=True)
    n = 5

    _run(server, lambda: _download_n(w, n))

    assert server.counts["dp.get"] == n


@pytest.mark.parametrize("source", ["file", "non-seekable"])
def test_an_upload_only_a_skipped_endpoint_can_take_still_uses_it(config, tmp_path, monkeypatch, source):
    server = FakeFilesServer({"dp.initiate": always(500), "offload.initiate": always(500)}, DATA_PLANE)
    w = _client(config, endpoints_api=True)
    skip_after = files_mixin.FilesExt._ENDPOINT_SKIP_AFTER_FAILURES

    # Uploads fail on the storage proxy and on presigned URLs and complete on the workspace, so both are skipped.
    _run(server, lambda: [_upload(w, "file", LARGE, False, tmp_path) for _ in range(skip_after)])
    assert [e.kind for e in w.files._upload_health.order(w.files._upload_endpoints()).endpoints] == [
        files_mixin._ResolvedEndpoint.FILES_API_V2
    ]
    # Now over the workspace's single-shot limit (a file), or of unknown size (a stream), so only the skipped multipart
    # endpoints can take it.
    monkeypatch.setattr(files_mixin, "_WORKSPACE_MAX_SINGLE_SHOT_SIZE", len(LARGE) - 1)
    server.faults.clear()
    server.stored.clear()

    _run(server, lambda: _upload(w, source, LARGE, False, tmp_path))

    assert server.stored == {"dp": LARGE}


def test_download_failures_do_not_change_how_uploads_send_data(config, tmp_path):
    # Built-in order: presigned URLs, then the workspace. Presigned downloads keep failing; presigned uploads work.
    server = _download_server({"offload.download-url": always(500)})
    w = _client(config, endpoints_api=True)
    _run(server, lambda: _download_n(w, files_mixin.FilesExt._ENDPOINT_SKIP_AFTER_FAILURES))
    assert w.files._transfer_endpoints().endpoints[0].kind == files_mixin._ResolvedEndpoint.FILES_API_V2

    _run(server, lambda: _upload(w, "file", LARGE, True, tmp_path))

    # Still a parallel multipart upload to presigned URLs, not a single shot to the workspace.
    assert server.stored == {"offload": LARGE}


def test_a_probe_a_transfer_never_tries_goes_to_the_next_transfer(config, tmp_path):
    # Built-in order: presigned URLs, then the workspace.
    server = FakeFilesServer({"offload.part-urls": always(500)})
    w = _client(config, endpoints_api=True)
    skip_after = files_mixin.FilesExt._ENDPOINT_SKIP_AFTER_FAILURES

    def upload(data: bytes) -> None:
        server.stored.clear()
        _upload(w, "file", data, False, tmp_path)

    _run(server, lambda: [upload(LARGE) for _ in range(skip_after)])
    assert server.stored == {"floor": LARGE}
    server.faults.clear()
    config.clock.sleep(files_mixin.FilesExt._ENDPOINT_SKIP_INITIAL_SECONDS)
    # A small upload is ordered while presigned URLs are due a probe, but takes no presigned request.
    _run(server, lambda: upload(SMALL))
    assert server.stored == {"floor": SMALL}

    _run(server, lambda: upload(LARGE))

    # The probe went to this upload, which tried presigned URLs first.
    assert server.stored == {"offload": LARGE}


def test_a_skipped_endpoint_is_not_tried_even_when_the_others_fail(config):
    server = _download_server({"dp.get": always(500)}, DATA_PLANE)
    w = _client(config, endpoints_api=True)
    _run(server, lambda: _download_n(w, files_mixin.FilesExt._ENDPOINT_SKIP_AFTER_FAILURES))
    # The storage proxy is skipped, then every other endpoint fails too.
    server.faults = {"offload.download-url": always(500), "floor.get": always(500)}
    dp_before = server.counts["dp.get"]

    with pytest.raises(InternalError):
        _run(server, lambda: _download(w))

    assert server.counts["dp.get"] == dp_before


@pytest.mark.parametrize("download", ["stream", "to-file"])
def test_the_last_endpoint_keeps_its_retries_when_an_endpoint_is_skipped(config, download):
    # Built-in order: presigned URLs, then the workspace. Presigned downloads keep failing, as behind a storage firewall.
    server = _download_server({"offload.get": always(403)})
    w = _client(config, endpoints_api=True)

    def transfer():
        return _download(w) if download == "stream" else _download_to(w, False)

    _run(server, lambda: [transfer() for _ in range(files_mixin.FilesExt._ENDPOINT_SKIP_AFTER_FAILURES)])
    offload_before = server.counts["offload.get"]
    # The workspace throttles the next request once.
    server.faults["floor.get"] = on_calls(503, server.counts["floor.get"] + 1)
    result = {}

    _run(server, lambda: result.update(data=transfer()))

    # The workspace is still the last endpoint, so it retried the 503 rather than handing the transfer to presigned URLs.
    assert result["data"] == LARGE
    assert server.counts["offload.get"] == offload_before


@pytest.mark.parametrize(
    "fault_op, transfer",
    [("offload.download-url", "download"), ("offload.part-urls", "upload")],
    ids=["download-url", "upload-part-urls"],
)
def test_presigned_url_throttling_does_not_count_against_presigned_urls(config, tmp_path, fault_op, transfer):
    # Minting the URL keeps getting 429 until the retries before commit run out: a passing fault, not the endpoint's.
    server = _download_server({fault_op: always(429)}, [OFFLOAD_ENTRY, FLOOR_ENTRY])
    w = _client(config, endpoints_api=True)
    n = files_mixin.FilesExt._ENDPOINT_SKIP_AFTER_FAILURES + 2
    tried = []

    def transfers():
        for _ in range(n):
            before = server.counts[fault_op]
            if transfer == "download":
                assert _download(w) == LARGE
            else:
                server.stored.clear()
                _upload(w, "file", LARGE, False, tmp_path)
                assert server.stored == {"floor": LARGE}
            tried.append(server.counts[fault_op] > before)

    _run(server, transfers)

    assert tried == [True] * n


@pytest.mark.parametrize("source", ["file", "seekable"])
def test_an_upload_endpoint_that_keeps_failing_is_skipped(config, tmp_path, source):
    server = FakeFilesServer({"dp.single": always(500)}, DATA_PLANE)
    w = _client(config, endpoints_api=True)
    skip_after = files_mixin.FilesExt._ENDPOINT_SKIP_AFTER_FAILURES

    def uploads():
        for _ in range(skip_after + 2):
            server.stored.clear()
            _upload(w, source, SMALL, False, tmp_path)
            assert server.stored == {"floor": SMALL}

    _run(server, uploads)

    assert server.counts["dp.single"] == skip_after


@pytest.mark.parametrize(
    "source, data, use_parallel",
    [
        ("file", SMALL, False),
        # Their size is only known once read, so they reach the presigned path before they turn out to need a
        # single-shot upload.
        ("non-seekable", SMALL, False),
        ("non-seekable", b"", False),
        ("non-seekable", b"", True),
    ],
)
def test_small_upload_with_only_presigned_listed_uses_the_workspace(config, tmp_path, source, data, use_parallel):
    server = FakeFilesServer(plan=[OFFLOAD_ENTRY])
    w = _client(config, storage_proxy=False, endpoints_api=True)

    _run(server, lambda: _upload(w, source, data, use_parallel, tmp_path))

    assert server.calls[0] == "endpoints"
    assert server.stored == {"floor": data}


def test_upload_walks_the_non_data_plane_order_from_presigned_to_rig(config, tmp_path):
    server = FakeFilesServer({"offload.part": always(403)}, [OFFLOAD_ENTRY, RIG_ENTRY, FLOOR_ENTRY])
    w = _client(config, storage_proxy=False, endpoints_api=True)

    _run(server, lambda: _upload(w, "file", LARGE, False, tmp_path))

    assert server.endpoints_touched() == ["offload", "rig"]
    assert server.aborted == {"offload"}
    assert server.stored == {"rig": LARGE}
    server.assert_credentials()


@pytest.mark.parametrize("use_parallel", [False, True], ids=["sequential", "parallel"])
@pytest.mark.parametrize("source", SOURCES)
def test_large_upload_on_single_shot_only_endpoint_uses_single_shot(config, tmp_path, source, use_parallel):
    server = FakeFilesServer(plan=[FLOOR_ENTRY])
    w = _client(config, storage_proxy=False, endpoints_api=True)

    _run(server, lambda: _upload(w, source, LARGE, use_parallel, tmp_path))

    assert server.calls == ["endpoints", "floor.single"]
    assert server.stored == {"floor": LARGE}


@pytest.mark.parametrize("source", ["file", "seekable"])
def test_failed_single_shot_is_replayed_from_a_rereadable_source(config, tmp_path, source):
    single_shot_dp = {**DP_ENTRY, "multipart_upload_supported": False}
    server = FakeFilesServer({"dp.single": always(500)}, [single_shot_dp, OFFLOAD_ENTRY])
    w = _client(config, storage_proxy=False, endpoints_api=True)

    _run(server, lambda: _upload(w, source, LARGE, False, tmp_path))

    assert server.endpoints_touched() == ["dp", "offload"]
    assert server.stored == {"offload": LARGE}


def test_failed_single_shot_of_a_non_seekable_stream_cannot_be_replayed(config, tmp_path):
    # The whole stream was handed to the single-shot PUT, so nothing is left to send to the next endpoint.
    single_shot_dp = {**DP_ENTRY, "multipart_upload_supported": False}
    server = FakeFilesServer({"dp.single": always(500)}, [single_shot_dp, OFFLOAD_ENTRY])
    w = _client(config, storage_proxy=False, endpoints_api=True)

    with pytest.raises(InternalError):
        _run(server, lambda: _upload(w, "non-seekable", LARGE, False, tmp_path))

    assert server.endpoints_touched() == ["dp"]


@pytest.mark.parametrize("download", ["stream", "to-file", "parallel"])
def test_download_follows_the_workspace_list(config, download):
    server = _download_server({"offload.get": always(403)}, [OFFLOAD_ENTRY, FLOOR_ENTRY])
    w = _client(config, storage_proxy=True, endpoints_api=True)
    result = {}

    def run():
        if download == "stream":
            result.update(data=_download(w))
        else:
            result.update(data=_download_to(w, download == "parallel", parallelism=2))

    _run(server, run)

    assert result["data"] == LARGE
    assert "probe" not in server.calls
    assert server.endpoints_touched() == ["offload", "floor"]
    server.assert_credentials()
