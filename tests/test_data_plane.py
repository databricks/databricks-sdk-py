import logging
import re
import sys
import threading
import time
from datetime import datetime, timedelta
from unittest.mock import patch
from urllib import parse

import pytest
import requests

from databricks.sdk import WorkspaceClient, data_plane, errors, oauth
from databricks.sdk.config import Config
from databricks.sdk.credentials_provider import OAuthCredentialsProvider, OauthCredentialsStrategy
from databricks.sdk.oauth import SessionCredentials, Token
from databricks.sdk.service.serving import QueryEndpointResponse

from .clock import FakeClock

cp_token = Token(access_token="control plane token", token_type="type", expiry=datetime.now() + timedelta(hours=1))
dp_token = Token(access_token="data plane token", token_type="type", expiry=datetime.now() + timedelta(hours=1))


def success_callable(token: oauth.Token):
    def success() -> oauth.Token:
        return token

    return success


def test_endpoint_token_source_get_token(config):
    token_source = data_plane.DataPlaneEndpointTokenSource(
        config.host, success_callable(cp_token), "authDetails", disable_async=True
    )

    with patch("databricks.sdk.oauth.retrieve_token", return_value=dp_token) as retrieve_token:
        token_source.token()

    retrieve_token.assert_called_once()
    args, kwargs = retrieve_token.call_args

    assert kwargs["token_url"] == config.host + "/oidc/v1/token"
    assert kwargs["params"] == parse.urlencode(
        {
            "grant_type": "urn:ietf:params:oauth:grant-type:jwt-bearer",
            "authorization_details": "authDetails",
            "assertion": cp_token.access_token,
        }
    )
    assert kwargs["headers"] == {"Content-Type": "application/x-www-form-urlencoded"}


def test_token_source_get_token_not_existing(config):
    token_source = data_plane.DataPlaneTokenSource(config.host, success_callable(cp_token), disable_async=True)

    with patch("databricks.sdk.oauth.retrieve_token", return_value=dp_token) as retrieve_token:
        result_token = token_source.token(endpoint="endpoint", auth_details="authDetails")

    retrieve_token.assert_called_once()
    assert result_token.access_token == dp_token.access_token
    assert "endpoint:authDetails" in token_source._token_sources


class MockEndpointTokenSource:
    def __init__(self, token: oauth.Token):
        self._token = token

    def token(self):
        return self._token


def test_token_source_get_token_existing(config):
    another_token = Token(access_token="another token", token_type="type", expiry=datetime.now() + timedelta(hours=1))
    token_source = data_plane.DataPlaneTokenSource(config.host, success_callable(cp_token), disable_async=True)
    token_source._token_sources["endpoint:authDetails"] = MockEndpointTokenSource(another_token)

    with patch("databricks.sdk.oauth.retrieve_token", return_value=dp_token) as retrieve_token:
        result_token = token_source.token(endpoint="endpoint", auth_details="authDetails")

    retrieve_token.assert_not_called()
    assert result_token.access_token == another_token.access_token


def test_serving_endpoint_data_plane_discovers_exchanges_and_queries_over_http(requests_mock):
    control_plane_token = Token(access_token="control-plane-token", token_type="Bearer")
    credentials_strategy = OauthCredentialsStrategy(
        "fixture-oauth",
        lambda _: OAuthCredentialsProvider(
            lambda: {"Authorization": "Bearer control-plane-token"},
            lambda: control_plane_token,
        ),
    )
    config = Config(
        host="http://localhost",
        workspace_id="12345",
        credentials_strategy=credentials_strategy,
        disable_async_token_refresh=True,
    )
    endpoint_name = "route-optimized"
    data_plane_url = "https://data-plane.example/invocations"
    authorization_details = '{"type":"query","resource":"route-optimized"}'
    requests_mock.get(
        f"http://localhost/api/2.0/serving-endpoints/{endpoint_name}",
        json={
            "name": endpoint_name,
            "data_plane_info": {
                "query_info": {
                    "endpoint_url": data_plane_url,
                    "authorization_details": authorization_details,
                }
            },
        },
    )
    requests_mock.post(
        "http://localhost/oidc/v1/token",
        json={"access_token": "data-plane-token", "token_type": "Bearer", "expires_in": 3600},
    )
    requests_mock.post(
        data_plane_url,
        json={"predictions": [0.75]},
        headers={"served-model-name": "model-v1"},
    )

    response = WorkspaceClient(config=config).serving_endpoints_data_plane.query(
        name=endpoint_name,
        dataframe_records=[{"col": 1.0}],
    )

    discovery_request, exchange_request, query_request = requests_mock.request_history
    assert response.predictions == [0.75]
    assert response.served_model_name == "model-v1"
    assert discovery_request.method == "GET"
    assert discovery_request.headers["Authorization"] == "Bearer control-plane-token"
    assert parse.parse_qs(exchange_request.text) == {
        "assertion": ["control-plane-token"],
        "authorization_details": [authorization_details],
        "grant_type": ["urn:ietf:params:oauth:grant-type:jwt-bearer"],
    }
    assert exchange_request.headers["Content-Type"] == "application/x-www-form-urlencoded"
    assert query_request.url == data_plane_url
    assert query_request.headers["Authorization"] == "Bearer data-plane-token"
    assert query_request.headers["X-Databricks-Workspace-Id"] == "12345"
    assert query_request.json() == {"dataframe_records": [{"col": 1.0}]}


def _data_plane_client(control_plane_token=None, **config_kwargs) -> WorkspaceClient:
    """control_plane_token: a callable returning the control-plane Token; a fixed token by default."""
    if control_plane_token is None:
        fixed_token = Token(access_token="control-plane-token", token_type="Bearer")
        control_plane_token = lambda: fixed_token  # noqa: E731
    credentials_strategy = OauthCredentialsStrategy(
        "fixture-oauth",
        lambda _: OAuthCredentialsProvider(
            lambda: {"Authorization": f"Bearer {control_plane_token().access_token}"},
            control_plane_token,
        ),
    )
    config = Config(
        host="http://localhost",
        workspace_id="12345",
        credentials_strategy=credentials_strategy,
        disable_async_token_refresh=True,
        **config_kwargs,
    )
    return WorkspaceClient(config=config)


def _register_data_plane(requests_mock, endpoint_name):
    """Registers the token exchange and data-plane query of endpoint_name; the caller registers its lookup."""
    requests_mock.post(
        "http://localhost/oidc/v1/token",
        json={"access_token": "data-plane-token", "token_type": "Bearer", "expires_in": 3600},
    )
    requests_mock.post(f"https://data-plane.example/{endpoint_name}/invocations", json={"predictions": [1]})


def _endpoint_json(endpoint_name):
    return {
        "name": endpoint_name,
        "data_plane_info": {
            "query_info": {
                "endpoint_url": f"https://data-plane.example/{endpoint_name}/invocations",
                "authorization_details": f'{{"resource":"{endpoint_name}"}}',
            }
        },
    }


def _wait_for_lookup_waiters(count):
    """Waits until count threads block on another thread's endpoint lookup; False after 5 seconds."""
    deadline = time.monotonic() + 5
    while time.monotonic() < deadline:
        # A waiter blocks in Lock.acquire, which has no Python frame, so its innermost frame is the lookup method.
        waiting = [f for f in sys._current_frames().values() if f.f_code.co_name.startswith("_data_plane_info_")]
        if len(waiting) >= count:
            return True
        time.sleep(0.01)
    return False


def _query_response(predictions):
    """The full response that a query gets for a data-plane reply of {"predictions": predictions}."""
    return QueryEndpointResponse(choices=[], data=[], predictions=predictions)


def _query_concurrently(w, endpoint_name, callers):
    """Runs callers concurrent queries of endpoint_name and returns each caller's result or exception."""
    start = threading.Barrier(callers)
    outcomes = [None] * callers

    def query(i):
        start.wait()
        try:
            outcomes[i] = w.serving_endpoints_data_plane.query(name=endpoint_name, dataframe_records=[{"col": 1.0}])
        except BaseException as e:
            outcomes[i] = e

    # Daemon threads, so that a caller stuck on a lookup fails the test instead of blocking interpreter exit.
    threads = [threading.Thread(target=query, args=(i,), daemon=True) for i in range(callers)]
    for t in threads:
        t.start()
    for t in threads:
        t.join(timeout=30)
        assert not t.is_alive()
    return outcomes


def test_concurrent_first_queries_share_one_endpoint_lookup(requests_mock):
    # Catches concurrent first calls each sending their own lookup, a burst against the workspace rate limit.
    callers = 8

    def lookup_response(_request, _context):
        assert _wait_for_lookup_waiters(callers - 1)
        return _endpoint_json("shared")

    lookup = requests_mock.get("http://localhost/api/2.0/serving-endpoints/shared", json=lookup_response)
    _register_data_plane(requests_mock, "shared")
    w = _data_plane_client()

    outcomes = _query_concurrently(w, "shared", callers)

    assert (outcomes, lookup.call_count) == ([_query_response([1])] * callers, 1)


def test_failed_endpoint_lookup_fails_only_its_caller_and_the_next_waiter_looks_up_again(requests_mock):
    # Catches a failure that is cached or handed to the callers that waited for the failed lookup.
    callers = 4
    lookups = []

    def lookup_response(request, context):
        lookups.append(request)
        if len(lookups) == 1:
            assert _wait_for_lookup_waiters(callers - 1)
            context.status_code = 404
            return {"error_code": "RESOURCE_DOES_NOT_EXIST", "message": "endpoint not found"}
        return _endpoint_json("flaky")

    requests_mock.get("http://localhost/api/2.0/serving-endpoints/flaky", json=lookup_response)
    _register_data_plane(requests_mock, "flaky")
    w = _data_plane_client()

    outcomes = _query_concurrently(w, "flaky", callers)

    failures = [(type(o), str(o)) for o in outcomes if isinstance(o, BaseException)]
    responses = [o for o in outcomes if not isinstance(o, BaseException)]
    expected = ([(errors.ResourceDoesNotExist, "endpoint not found")], [_query_response([1])] * (callers - 1), 2)
    assert (failures, responses, len(lookups)) == expected


class _HangingControlPlaneToken:
    """A control-plane token callable whose next call after hang_next() blocks, as a stuck credential callback does."""

    def __init__(self):
        self._hang_next = False
        self.hung = threading.Event()
        self.release = threading.Event()

    def hang_next(self):
        self._hang_next = True

    def __call__(self):
        if self._hang_next:
            self._hang_next = False
            self.hung.set()
            self.release.wait(timeout=30)
        return Token(access_token="control-plane-token", token_type="Bearer")


def _query_with_hung_lookup(w, endpoint_name, control_plane_token):
    """Starts a query of endpoint_name that hangs in its lookup, and returns its thread and outcome list."""
    hung_outcome = []

    def hung_query():
        hung_outcome.append(w.serving_endpoints_data_plane.query(name=endpoint_name, dataframe_records=[{"col": 1.0}]))

    control_plane_token.hang_next()
    hung_caller = threading.Thread(target=hung_query, daemon=True)
    hung_caller.start()
    assert control_plane_token.hung.wait(timeout=5)
    return hung_caller, hung_outcome


@pytest.mark.parametrize(
    "other_endpoint,wait_seconds,lookups",
    [
        # Catches a call that waits forever, or fails, behind a lookup that hangs in a credential callback.
        ("hung", 1, {"hung": 2}),
        # Catches a lookup of one endpoint that blocks the lookups of other endpoints. With the default wait, longer
        # than the test waits for a call, a blocked call fails the test instead of falling back to its own lookup.
        ("other", 300, {"hung": 1, "other": 1}),
    ],
    ids=["same_endpoint_falls_back_to_its_own_lookup", "other_endpoint_does_not_wait"],
)
def test_query_while_an_endpoint_lookup_hangs(requests_mock, other_endpoint, wait_seconds, lookups):
    registered = {}
    for name in lookups:
        url = f"http://localhost/api/2.0/serving-endpoints/{name}"
        registered[name] = requests_mock.get(url, json=_endpoint_json(name))
        _register_data_plane(requests_mock, name)
    control_plane_token = _HangingControlPlaneToken()
    w = _data_plane_client(control_plane_token=control_plane_token)
    hung_caller, hung_outcome = _query_with_hung_lookup(w, "hung", control_plane_token)

    with patch("databricks.sdk.service.serving._DATA_PLANE_INFO_LOOKUP_WAIT_SECONDS", wait_seconds):
        outcomes = _query_concurrently(w, other_endpoint, 1)
    control_plane_token.release.set()
    hung_caller.join(timeout=30)

    expected = _query_response([1])
    call_counts = {name: m.call_count for name, m in registered.items()}
    assert (outcomes, hung_outcome, call_counts) == ([expected], [expected], lookups)


_TOKEN_URL = "http://localhost/oidc/v1/token"
_TOKEN_JSON = {"access_token": "data-plane-token", "token_type": "Bearer", "expires_in": 3600}


def _endpoint_token_source(clock, cpts=None):
    return data_plane.DataPlaneEndpointTokenSource(
        "http://localhost", cpts or success_callable(cp_token), "authDetails", disable_async=True, clock=clock
    )


def _throttled(headers=None, text="slow down"):
    return {"status_code": 429, "headers": headers or {}, "text": text}


_JSON_HEADERS = {"Content-Type": "application/json"}


class _RecordingClock(FakeClock):
    def __init__(self):
        super().__init__()
        self.sleeps = []

    def sleep(self, seconds: float) -> None:
        self.sleeps.append(seconds)
        super().sleep(seconds)


def _uniform_at(fraction):
    """Stands in for random.uniform, returning the value at fraction of the way from low to high."""
    return lambda low, high: low + (high - low) * fraction


@pytest.mark.parametrize(
    "failures,fraction,sleeps",
    [
        # A Retry-After longer than the backoff delay is the wait, with no jitter added.
        ([_throttled({"Retry-After": "2"})], 0.5, [2]),
        ([_throttled({"Retry-After": "3"})] * 2, 1, [3, 3]),
        # A backoff delay longer than Retry-After is the wait.
        ([_throttled({"Retry-After": "1"})] * 2, 1, [1, 2]),
        # Unusable values, 0 and dates in the past are no hint, so only the backoff applies.
        ([_throttled({"Retry-After": "-5"})], 0.5, [0.5]),
        ([_throttled({"Retry-After": "soon"})], 0.5, [0.5]),
        ([_throttled({"Retry-After": "0"})] * 2, 1, [1, 2]),
        ([_throttled({"Retry-After": "Wed, 21 Oct 2015 07:28:00 GMT"})] * 2, 1, [1, 2]),
        # The wait limits of the first two retries are 1 and 2 seconds, and a delay can be as short as 0.
        ([_throttled()] * 2, 1, [1, 2]),
        ([_throttled()] * 2, 0, [0, 0]),
        # The status, not an unusable JSON body, decides the retry.
        ([_throttled(_JSON_HEADERS, "<html>busy</html>")], 0.5, [0.5]),
        ([_throttled(_JSON_HEADERS, "[]")], 0.5, [0.5]),
        ([_throttled(_JSON_HEADERS, '{"error_description": 5}')], 0.5, [0.5]),
        ([{"status_code": 503, "text": "<html>busy</html>"}], 0.5, [0.5]),
        ([{"status_code": 503, "headers": {"Content-Type": "text/plain"}, "text": "unavailable"}], 0.5, [0.5]),
        ([{"exc": requests.ConnectionError}, {"exc": requests.ConnectTimeout}], 0.5, [0.5, 1]),
        ([{"exc": requests.exceptions.ChunkedEncodingError}, {"exc": requests.ConnectTimeout}], 0.5, [0.5, 1]),
    ],
    ids=[
        "retry_after",
        "retry_after_above_backoff",
        "retry_after_below_backoff",
        "negative_retry_after",
        "unparsable_retry_after",
        "zero_retry_after",
        "retry_after_past_date",
        "backoff_at_wait_limits",
        "backoff_at_zero",
        "malformed_json",
        "json_not_an_object",
        "summary_not_a_string",
        "no_content_type",
        "unavailable",
        "connection_error",
        "chunked_encoding_error",
    ],
)
def test_data_plane_token_exchange_retries_transient_failures(requests_mock, failures, fraction, sleeps):
    exchange = requests_mock.post(_TOKEN_URL, failures + [{"json": _TOKEN_JSON}])
    clock = _RecordingClock()

    with patch.object(data_plane.random, "uniform", _uniform_at(fraction)):
        outcome = _outcome(_endpoint_token_source(clock).token)

    assert (outcome, exchange.call_count, clock.sleeps) == (_EXCHANGED_TOKEN_FIELDS, len(failures) + 1, sleeps)


def test_data_plane_token_exchange_gives_up_after_three_attempts(requests_mock):
    exchange = requests_mock.post(_TOKEN_URL, status_code=503, text="unavailable")
    assertions = iter(["assertion-1", "assertion-2", "assertion-3"])

    def cpts():
        return Token(access_token=next(assertions), token_type="Bearer")

    outcome = _outcome(_endpoint_token_source(FakeClock(), cpts).token)

    sent = [parse.parse_qs(r.text)["assertion"] for r in exchange.request_history]
    assert (outcome, sent) == (
        (oauth._TokenRequestError, (b"unavailable",), 503, None),
        [["assertion-1"]] * 3,
    )


def test_queued_token_refreshes_fail_fast_after_a_refresh_gives_up(requests_mock):
    callers = 8
    throttled = True

    def token_response(_request, context):
        if not throttled:
            return _TOKEN_JSON
        context.status_code = 429
        context.headers["Retry-After"] = "2"
        return {"error": "slow_down"}

    exchange = requests_mock.post(_TOKEN_URL, json=token_response)
    clock = FakeClock()
    source = _endpoint_token_source(clock)
    start = threading.Barrier(callers)
    outcomes = [None] * callers

    def refresh(i):
        start.wait()
        try:
            outcomes[i] = source.token()
        except Exception as e:
            outcomes[i] = e

    threads = [threading.Thread(target=refresh, args=(i,), daemon=True) for i in range(callers)]
    for t in threads:
        t.start()
    for t in threads:
        t.join(timeout=30)
        assert not t.is_alive()

    # One retry cycle: three requests and two waits of Retry-After, which is longer than the backoff delays.
    assert (exchange.call_count, clock.time()) == (3, 4)
    assert [type(o) for o in outcomes] == [oauth._TokenRequestError] * callers
    fail_fast = [(o.status_code, o.retry_after) for o in outcomes if "not retrying" in str(o)]
    assert fail_fast == [(429, "2")] * (callers - 1)

    clock.sleep(2)
    throttled = False
    token = source.token()
    assert (token.access_token, exchange.call_count, source._recent_failure) == ("data-plane-token", 4, None)


def _refused_connection(request, _context):
    # As a real connection error does, it holds the request, whose body holds the control-plane token.
    raise requests.ConnectionError("connection refused", request=request)


@pytest.mark.parametrize(
    "response,expected_error",
    [
        ({"status_code": 429, "headers": {"Retry-After": "2"}, "text": "slow down"}, oauth._TokenRequestError),
        ({"text": _refused_connection}, requests.ConnectionError),
    ],
    ids=["throttled", "connection_error"],
)
def test_remembered_token_exchange_failure_holds_no_request_or_token(requests_mock, response, expected_error):
    requests_mock.post(_TOKEN_URL, [response])
    source = _endpoint_token_source(FakeClock(), success_callable(Token("secret-assertion", "Bearer")))
    with pytest.raises(expected_error) as given_up:
        source.token()

    with pytest.raises(expected_error) as fail_fast:
        source.token()

    fields = vars(source._recent_failure)
    assert not [v for v in fields.values() if isinstance(v, (BaseException, requests.Request, requests.Response))]
    assert "secret-assertion" not in repr(fields)
    original, fast = given_up.value, fail_fast.value
    assert ("not retrying" in str(fast), fast.__cause__, _error_fields(fast)) == (True, None, _error_fields(original))


def _error_fields(err):
    return getattr(err, "status_code", None), getattr(err, "retry_after", None)


_EXCHANGED_TOKEN_FIELDS = {"access_token": "data-plane-token", "token_type": "Bearer", "refresh_token": None}


def _outcome(call):
    """The fields of the token that call returns, or the type, args and fields of the error it raises."""
    try:
        token = call()
    except Exception as e:
        return type(e), e.args, *_error_fields(e)
    # The expiry is computed from the current time.
    return {key: value for key, value in vars(token).items() if key != "expiry"}


@pytest.mark.parametrize(
    "retry_after,expected,exchanges",
    [
        ("5", _EXCHANGED_TOKEN_FIELDS, 2),
        ("25", (oauth._TokenRequestError, (b"slow down",), 429, "25"), 1),
    ],
    ids=["retry_before_current_token_expires", "retry_after_current_token_expires"],
)
def test_data_plane_token_refresh_does_not_wait_past_current_token(requests_mock, retry_after, expected, exchanges):
    exchange = requests_mock.post(
        _TOKEN_URL,
        [{"status_code": 429, "headers": {"Retry-After": retry_after}, "text": "slow down"}, {"json": _TOKEN_JSON}],
    )
    source = _endpoint_token_source(FakeClock())
    # Counts as expired 20 seconds from now.
    source._update_token(Token("current", "Bearer", expiry=datetime.now() + timedelta(seconds=60)))

    assert (_outcome(source.refresh), exchange.call_count) == (expected, exchanges)


@pytest.mark.parametrize(
    "elapsed,expected,exchanges",
    [
        # The refresh gave up because Retry-After outlasts the current token. Until that token expires, refreshes
        # still fail fast.
        (
            10,
            (
                oauth._TokenRequestError,
                ("Data plane token exchange failed with HTTP 429; not retrying for another <seconds>",),
                429,
                "25",
            ),
            1,
        ),
        # Once it expires, the refresh that replaces it makes a new attempt.
        (20, _EXCHANGED_TOKEN_FIELDS, 2),
    ],
    ids=["before_current_token_expires", "after_current_token_expires"],
)
def test_data_plane_token_fail_fast_ends_when_current_token_expires(requests_mock, elapsed, expected, exchanges):
    exchange = requests_mock.post(
        _TOKEN_URL,
        [{"status_code": 429, "headers": {"Retry-After": "25"}, "text": "slow down"}, {"json": _TOKEN_JSON}],
    )
    clock = FakeClock()
    source = _endpoint_token_source(clock)
    # Counts as expired 20 seconds from now.
    source._update_token(Token("current", "Bearer", expiry=datetime.now() + timedelta(seconds=60)))
    with pytest.raises(oauth._TokenRequestError):
        source.refresh()

    clock.sleep(elapsed)
    if elapsed >= 20:
        # FakeClock does not move the wall clock that token expiry is checked against.
        source._update_token(Token("current", "Bearer", expiry=datetime.now() - timedelta(seconds=1)))
    # What both an async refresh and the blocking refresh of an expired token call.
    outcome = _outcome(source.refresh)

    if isinstance(outcome, tuple):
        # The remaining seconds depend on how long the test took to run.
        outcome = (outcome[0], (re.sub(r"[0-9.]+s$", "<seconds>", outcome[1][0]),), *outcome[2:])
    assert (outcome, exchange.call_count) == (expected, exchanges)


def test_refresh_token_grant_is_not_retried(requests_mock):
    exchange = requests_mock.post(
        _TOKEN_URL, status_code=429, headers={"Content-Type": "text/plain", "Retry-After": "1"}, text="slow down"
    )
    expired = Token("expired", "Bearer", refresh_token="refresh", expiry=datetime.now() - timedelta(hours=1))
    credentials = SessionCredentials(expired, _TOKEN_URL, "client-id")

    with pytest.raises(ValueError):
        credentials.token()

    assert exchange.call_count == 1


@pytest.mark.parametrize(
    "response,expected",
    [
        *[
            (
                {
                    "status_code": status_code,
                    "headers": {"Content-Type": "text/plain", "Retry-After": "1"},
                    "text": "no",
                },
                (oauth._TokenRequestError, (b"no",), status_code, "1"),
            )
            for status_code in (400, 401, 500, 502)
        ],
        # Only a 429 or 503 is read without a usable body, so other statuses fail as for any token request.
        (
            {"status_code": 400, "headers": {"Retry-After": "1"}, "text": "no"},
            (KeyError, ("content-type",), None, None),
        ),
        ({"exc": requests.exceptions.SSLError}, (requests.exceptions.SSLError, (), None, None)),
        # A Retry-After that leaves no budget for the retry is not waited for, so that a server value cannot hold the
        # token source's lock for long.
        (_throttled({"Retry-After": "30"}), (oauth._TokenRequestError, (b"slow down",), 429, "30")),
        (_throttled({"Retry-After": "3600"}), (oauth._TokenRequestError, (b"slow down",), 429, "3600")),
        (
            _throttled({"Retry-After": "Fri, 01 Jan 2100 00:00:00 GMT"}),
            (oauth._TokenRequestError, (b"slow down",), 429, "Fri, 01 Jan 2100 00:00:00 GMT"),
        ),
        # Too large to add to a time unless capped.
        (_throttled({"Retry-After": "1" * 400}), (oauth._TokenRequestError, (b"slow down",), 429, "1" * 400)),
    ],
    ids=[
        "400",
        "401",
        "500",
        "502",
        "400_without_content_type",
        "tls_error",
        "retry_after_at_budget",
        "retry_after_past_budget",
        "retry_after_date_past_budget",
        "retry_after_hundreds_of_digits",
    ],
)
def test_data_plane_token_exchange_does_not_retry(requests_mock, response, expected):
    exchange = requests_mock.post(_TOKEN_URL, [response, {"json": _TOKEN_JSON}])
    clock = FakeClock()

    outcome = _outcome(_endpoint_token_source(clock).token)

    assert (outcome, exchange.call_count, clock.time()) == (expected, 1, 0)


@pytest.mark.parametrize(
    "expires_while_waiting,expected,exchanges",
    [
        (False, _EXCHANGED_TOKEN_FIELDS, 2),
        # Sending it would fail, and getting a new one could take longer than the budget.
        (True, (oauth._TokenRequestError, (b"throttled",), 429, None), 1),
    ],
    ids=["reused", "expired_while_waiting"],
)
def test_data_plane_token_exchange_retry_does_not_call_control_plane_token_again(
    requests_mock, expires_while_waiting, expected, exchanges
):
    control_plane_token = Token("control plane token", "Bearer", expiry=datetime.now() + timedelta(hours=1))

    def throttled(_request, context):
        if expires_while_waiting:
            control_plane_token.expiry = datetime.now()
        context.status_code = 429
        return "throttled"

    exchange = requests_mock.post(_TOKEN_URL, [{"text": throttled}, {"json": _TOKEN_JSON}])
    clock = FakeClock()
    calls = []

    def slow_after_first_call():
        # A refresh of the control-plane token that takes longer than the whole retry budget.
        calls.append(1)
        if len(calls) > 1:
            clock.sleep(60)
        return control_plane_token

    outcome = _outcome(_endpoint_token_source(clock, slow_after_first_call).token)

    assert (outcome, exchange.call_count, len(calls), clock.time() < 2) == (expected, exchanges, 1, True)


@pytest.mark.parametrize(
    "headers,expected_first",
    [
        ({"Retry-After": "10"}, (oauth._TokenRequestError, (b"throttled",), 429, "10")),
        ({}, (oauth._TokenRequestError, (b"throttled",), 429, None)),
    ],
    ids=["retry_after", "backoff"],
)
def test_data_plane_token_give_up_after_waiting_does_not_fail_fast(requests_mock, headers, expected_first):
    # The wait asked for has already passed when the retry is dropped, so the next refresh makes a new attempt.
    control_plane_token = Token("control plane token", "Bearer", expiry=datetime.now() + timedelta(hours=1))

    def throttled_and_assertion_expires(_request, context):
        control_plane_token.expiry = datetime.now()
        context.status_code = 429
        context.headers.update(headers)
        return "throttled"

    exchange = requests_mock.post(_TOKEN_URL, [{"text": throttled_and_assertion_expires}, {"json": _TOKEN_JSON}])
    source = _endpoint_token_source(FakeClock(), success_callable(control_plane_token))

    first = _outcome(source.refresh)
    second = _outcome(source.refresh)

    if isinstance(second, tuple):
        # The remaining seconds depend on the jitter.
        second = (second[0], (re.sub(r"[0-9.]+s$", "<seconds>", second[1][0]),), *second[2:])
    assert (first, second, exchange.call_count) == (expected_first, _EXCHANGED_TOKEN_FIELDS, 2)


@pytest.mark.parametrize(
    "failures,fraction,sleeps,fail_fast_seconds",
    [
        # Without a hint, the fail-fast lasts the 4-second wait limit of the third retry, which is not made.
        ([_throttled()] * 3, 0.5, [0.5, 1], 4),
        ([_throttled({"Retry-After": "0"})] * 3, 0, [0, 0], 4),
        # With a hint, it lasts the hint.
        ([_throttled({"Retry-After": "2"})] * 3, 0.5, [2, 2], 2),
        # Also when the retry is dropped because its wait would use up the budget.
        ([_throttled({"Retry-After": "20"})] * 2, 0.5, [20], 20),
    ],
    ids=["no_hint", "zero_retry_after", "retry_after", "retry_after_past_budget"],
)
def test_data_plane_token_fail_fast_lasts_the_hint_or_the_wait_limit(
    requests_mock, failures, fraction, sleeps, fail_fast_seconds
):
    exchange = requests_mock.post(_TOKEN_URL, failures + [{"json": _TOKEN_JSON}])
    clock = _RecordingClock()
    source = _endpoint_token_source(clock)

    with patch.object(data_plane.random, "uniform", _uniform_at(fraction)):
        given_up = _outcome(source.token)
        sleeps_before_giving_up = list(clock.sleeps)
        fail_fast = _outcome(source.token)
        clock.sleep(fail_fast_seconds)
        after_fail_fast = _outcome(source.token)

    retry_after = failures[-1]["headers"].get("Retry-After")
    message = f"Data plane token exchange failed with HTTP 429; not retrying for another {fail_fast_seconds:.2f}s"
    assert (given_up, sleeps_before_giving_up, fail_fast, after_fail_fast, exchange.call_count) == (
        (oauth._TokenRequestError, (b"slow down",), 429, retry_after),
        sleeps,
        (oauth._TokenRequestError, (message,), 429, retry_after),
        _EXCHANGED_TOKEN_FIELDS,
        len(failures) + 1,
    )


def test_data_plane_token_exchange_retry_logs_no_secrets(requests_mock, caplog):
    requests_mock.post(
        _TOKEN_URL,
        [{"status_code": 429, "text": "secret-error-body"}, {"json": _TOKEN_JSON}],
    )
    cpts = success_callable(Token(access_token="secret-assertion", token_type="Bearer"))

    with caplog.at_level(logging.DEBUG, logger="databricks.sdk.data_plane"):
        _endpoint_token_source(FakeClock(), cpts).token()

    messages = [r.getMessage() for r in caplog.records if r.name == "databricks.sdk.data_plane"]
    assert len(messages) == 1
    assert "HTTP 429" in messages[0]
    for secret in ("secret-assertion", "secret-error-body", "authDetails", "data-plane-token"):
        assert secret not in messages[0]


def test_data_plane_token_exchange_timeout_fits_retry_budget(requests_mock):
    exchange = requests_mock.post(
        _TOKEN_URL,
        [{"status_code": 429, "headers": {"Retry-After": "25"}, "text": "slow down"}, {"json": _TOKEN_JSON}],
    )
    clock = FakeClock()
    source = data_plane.DataPlaneEndpointTokenSource(
        "http://localhost", success_callable(cp_token), "authDetails", disable_async=True, clock=clock
    )

    source.token()

    # The second gets what remains of the budget after the 25-second wait, which is longer than the backoff delay.
    timeouts = [r.timeout for r in exchange.request_history]
    assert (timeouts, clock.time()) == ([30, 5], 25)


@pytest.mark.parametrize(
    "http_timeout_seconds",
    [None, 7, 120],
    ids=["unset", "below_minimum", "above_minimum"],
)
def test_data_plane_token_exchange_timeout_ignores_http_timeout_seconds(requests_mock, http_timeout_seconds):
    # Other token requests never time out sooner than 60 seconds, which is longer than the 30 second budget.
    requests_mock.get("http://localhost/api/2.0/serving-endpoints/timed", json=_endpoint_json("timed"))
    _register_data_plane(requests_mock, "timed")
    w = _data_plane_client(http_timeout_seconds=http_timeout_seconds)

    w.serving_endpoints_data_plane.query(name="timed", dataframe_records=[{"col": 1.0}])

    timeouts = [r.timeout for r in requests_mock.request_history if r.url == _TOKEN_URL]
    assert timeouts == [pytest.approx(30, abs=1)]
