from __future__ import annotations

import email.utils
import logging
import random
import threading
import time
from dataclasses import dataclass
from datetime import datetime, timezone
from typing import Callable, Optional
from urllib import parse

import requests

from databricks.sdk import oauth
from databricks.sdk.clock import Clock
from databricks.sdk.oauth import Token

URL_ENCODED_CONTENT_TYPE = "application/x-www-form-urlencoded"
JWT_BEARER_GRANT_TYPE = "urn:ietf:params:oauth:grant-type:jwt-bearer"
OIDC_TOKEN_PATH = "/oidc/v1/token"

logger = logging.getLogger(__name__)

# A refresh runs while holding the token source's lock, or on one of the async refresh workers that every token source
# in the process shares, so retries must stay short. The budget covers the waits and the exchange requests. Each request
# times out when the budget is used up, after at least 1 second. Config.http_timeout_seconds does not apply, since other
# token requests never time out sooner than 60 seconds, which is longer than the budget.
_TOKEN_EXCHANGE_MAX_ATTEMPTS = 3
_TOKEN_EXCHANGE_RETRY_BUDGET_SECONDS = 30
# Full-jitter exponential backoff: each retry waits a random time of up to its wait limit, which is 1 second for the
# first retry and doubles for each next one, up to 60 seconds.
_TOKEN_EXCHANGE_INITIAL_WAIT_LIMIT_SECONDS = 1
_TOKEN_EXCHANGE_MAX_WAIT_LIMIT_SECONDS = 60
# Throttling and unavailability statuses, which are safe to retry.
_RETRYABLE_TOKEN_EXCHANGE_STATUS_CODES = (429, 503)


class _MonotonicClock(Clock):
    """Measures the retry budget, which must not move with wall-clock adjustments."""

    def time(self) -> float:
        return time.monotonic()

    def sleep(self, seconds: float) -> None:
        time.sleep(seconds)


class DataPlaneTokenSource:
    """
    EXPERIMENTAL Manages token sources for multiple DataPlane endpoints.
    """

    # TODO: Enable async once its stable. @oauth_credentials_provider must also have async enabled.
    def __init__(
        self,
        token_exchange_host: str,
        cpts: Callable[[], Token],
        disable_async: Optional[bool] = True,
        clock: Optional[Clock] = None,
    ):
        self._cpts = cpts
        self._token_exchange_host = token_exchange_host
        self._token_sources = {}
        self._disable_async = disable_async
        self._clock = clock
        self._lock = threading.Lock()

    def token(self, endpoint, auth_details):
        key = f"{endpoint}:{auth_details}"

        # First, try to read without acquiring the lock to avoid contention.
        # Reads are atomic, so this is safe.
        token_source = self._token_sources.get(key)
        if token_source:
            return token_source.token()

        # If token_source is not found, acquire the lock and check again.
        with self._lock:
            # Another thread might have created it while we were waiting for the lock.
            token_source = self._token_sources.get(key)
            if not token_source:
                token_source = DataPlaneEndpointTokenSource(
                    self._token_exchange_host,
                    self._cpts,
                    auth_details,
                    self._disable_async,
                    clock=self._clock,
                )
                self._token_sources[key] = token_source

        return token_source.token()


class DataPlaneEndpointTokenSource(oauth.Refreshable):
    """
    EXPERIMENTAL A token source for a specific DataPlane endpoint.
    """

    def __init__(
        self,
        token_exchange_host: str,
        cpts: Callable[[], Token],
        auth_details: str,
        disable_async: bool,
        clock: Optional[Clock] = None,
    ):
        super().__init__(disable_async=disable_async)
        self._auth_details = auth_details
        self._cpts = cpts
        self._token_exchange_host = token_exchange_host
        self._clock = clock or _MonotonicClock()
        # The last refresh that gave up on a retryable failure. Refresh calls fail fast until its deadline, instead of
        # each running a full retry cycle.
        self._recent_failure: Optional[_RecentFailure] = None

    def refresh(self) -> Token:
        start = self._clock.time()
        recent_failure = self._recent_failure
        if recent_failure is not None:
            if start < recent_failure.deadline:
                raise recent_failure.error(start)
            self._recent_failure = None
        budget_deadline = start + _TOKEN_EXCHANGE_RETRY_BUDGET_SECONDS
        validity_deadline = float("inf")
        # On the async path this runs without the lock. Reading the reference is still safe, because _update_token
        # replaces the token instead of changing it.
        current = self._token
        if current.valid and current.expiry:
            # The current token is still served while this refresh waits, and once it counts as expired token()
            # starts a refresh of its own, so waiting longer would only race that refresh.
            usable_for = current.expiry - oauth._TOKEN_EXPIRY_MARGIN - datetime.now(tz=current.expiry.tzinfo)
            validity_deadline = start + usable_for.total_seconds()
        attempt = 1
        # Fetched once, and its time counts against the budget. Retries reuse it, since a refresh of the control-plane
        # token cannot be bounded by what remains of the budget. Failures here are not retried.
        control_plane_token = self._cpts()
        while True:
            # At least a second, since a slow control-plane token can use up the budget. requests applies the timeout
            # to connecting and to each read, so a server that keeps sending bytes slowly can still hold one attempt
            # longer.
            timeout = max(1.0, budget_deadline - self._clock.time())
            try:
                return self._exchange(control_plane_token, timeout)
            except requests.exceptions.SSLError:
                # A certificate or TLS failure will not succeed on retry.
                raise
            except (
                oauth._TokenRequestError,
                requests.ConnectionError,
                requests.Timeout,
                # Raised when the connection drops while the response body is read.
                requests.exceptions.ChunkedEncodingError,
            ) as err:
                now = self._clock.time()
                if not self._is_retryable(err):
                    raise
                hint = self._server_hint(err)
                wait_limit = min(
                    _TOKEN_EXCHANGE_MAX_WAIT_LIMIT_SECONDS,
                    _TOKEN_EXCHANGE_INITIAL_WAIT_LIMIT_SECONDS * 2 ** (attempt - 1),
                )
                # Without a server hint, the fail-fast lasts the longest wait the dropped retry could have had.
                fail_fast = wait_limit if hint is None else hint
                if attempt >= _TOKEN_EXCHANGE_MAX_ATTEMPTS:
                    self._remember_failure(err, now, fail_fast, validity_deadline)
                    raise
                # Jitter, so that clients throttled together do not retry at the same moment. A server hint is a floor.
                wait = max(random.uniform(0, wait_limit), hint or 0.0)
                # Skip the retry if its wait would use up the budget or outlast the current token, so that a server's
                # Retry-After cannot hold the lock for long.
                if now + wait >= budget_deadline or now + wait > validity_deadline:
                    self._remember_failure(err, now, fail_fast, validity_deadline)
                    raise
                logger.debug(
                    f"Data plane token exchange ({JWT_BEARER_GRANT_TYPE}) failed with {self._failure_reason(err)} "
                    f"on attempt {attempt}/{_TOKEN_EXCHANGE_MAX_ATTEMPTS}; retrying in {wait:.2f}s"
                )
                self._clock.sleep(wait)
                # An oversleep can use up the budget, and a retry must not send an assertion that expired while
                # waiting.
                if self._clock.time() >= budget_deadline or not control_plane_token.valid:
                    # Timed from before the sleep, so that the fail-fast ends when the wait did.
                    self._remember_failure(err, now, wait, validity_deadline)
                    raise
                attempt += 1

    def _exchange(self, control_plane_token: Token, timeout: float) -> Token:
        headers = {"Content-Type": URL_ENCODED_CONTENT_TYPE}
        params = parse.urlencode(
            {
                "grant_type": JWT_BEARER_GRANT_TYPE,
                "authorization_details": self._auth_details,
                "assertion": control_plane_token.access_token,
            }
        )
        return oauth.retrieve_token(
            client_id="",
            client_secret="",
            token_url=self._token_exchange_host + OIDC_TOKEN_PATH,
            params=params,
            headers=headers,
            timeout=timeout,
            _retryable_status_codes=_RETRYABLE_TOKEN_EXCHANGE_STATUS_CODES,
        )

    def _remember_failure(self, err: Exception, now: float, fail_fast: float, validity_deadline: float) -> None:
        self._recent_failure = _RecentFailure(
            error_type=type(err),
            reason=self._failure_reason(err),
            status_code=getattr(err, "status_code", None),
            retry_after=getattr(err, "retry_after", None),
            # Not past the current token, so that the refresh that replaces it once it expires makes a new attempt.
            deadline=min(now + min(fail_fast, _TOKEN_EXCHANGE_RETRY_BUDGET_SECONDS), validity_deadline),
        )

    @staticmethod
    def _is_retryable(err: Exception) -> bool:
        if isinstance(err, oauth._TokenRequestError):
            return err.status_code in _RETRYABLE_TOKEN_EXCHANGE_STATUS_CODES
        return True

    @staticmethod
    def _server_hint(err: Exception) -> Optional[float]:
        """Returns the wait in seconds that the Retry-After of err asks for, or None if it asks for no wait."""
        if not isinstance(err, oauth._TokenRequestError):
            return None
        # A wait of 0 s, as from a past date, is no hint, so that the backoff and its fail-fast apply.
        return _parse_retry_after(err.retry_after) or None

    @staticmethod
    def _failure_reason(err: Exception) -> str:
        if isinstance(err, oauth._TokenRequestError):
            return f"HTTP {err.status_code}"
        return type(err).__name__


@dataclass(frozen=True)
class _RecentFailure:
    """What fail-fast errors need from a failure. The error itself is not kept, since its request and traceback hold
    the control-plane token."""

    error_type: type
    reason: str
    status_code: Optional[int]
    retry_after: Optional[str]
    deadline: float

    def error(self, now: float) -> Exception:
        """Returns a new error of the failure's type, so that existing handlers still match it."""
        message = (
            f"Data plane token exchange failed with {self.reason}; not retrying for another {self.deadline - now:.2f}s"
        )
        if issubclass(self.error_type, oauth._TokenRequestError):
            return self.error_type(message, self.status_code, self.retry_after)
        return self.error_type(message)


def _parse_retry_after(value: Optional[str]) -> Optional[float]:
    """Returns the wait that a Retry-After value of delay seconds or an HTTP date asks for, or None if it is malformed.

    The wait is capped at the retry budget, since a longer one gives up the same way, and a value of hundreds of
    digits is too large to add to a time."""
    if value is None:
        return None
    try:
        seconds = int(value)
    except ValueError:
        pass
    else:
        return float(min(seconds, _TOKEN_EXCHANGE_RETRY_BUDGET_SECONDS)) if seconds >= 0 else None
    try:
        date = email.utils.parsedate_to_datetime(value)
    except (TypeError, ValueError):
        return None
    if date.tzinfo is None:
        date = date.replace(tzinfo=timezone.utc)
    # An HTTP date is wall-clock time, unlike the monotonic clock of the retry budget. A past date asks for no wait.
    return min(max(0.0, (date - datetime.now(timezone.utc)).total_seconds()), _TOKEN_EXCHANGE_RETRY_BUDGET_SECONDS)


@dataclass
class DataPlaneDetails:
    """
    Contains details required to query a DataPlane endpoint.
    """

    endpoint_url: str
    """URL used to query the endpoint through the DataPlane."""
    token: Token
    """Token to query the DataPlane endpoint."""
