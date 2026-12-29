import configparser
import copy
import datetime
import logging
import os
import pathlib
import re
import urllib.parse
from dataclasses import dataclass
from typing import Callable, Dict, Iterable, List, Optional

import requests

from . import useragent
from ._base_client import _BaseClient, _fix_host_if_needed, _parse_host
from .client_types import ClientType, HostType
from .clock import Clock, RealClock
from .credentials_provider import CredentialsStrategy, DefaultCredentials, OAuthCredentialsProvider
from .environments import ALL_ENVS, AzureEnvironment, Cloud, DatabricksEnvironment, get_environment_for_hostname
from .oauth import (
    OidcEndpoints,
    Token,
    get_azure_entra_id_workspace_endpoints,
    get_endpoints_from_url,
    get_host_metadata,
)

logger = logging.getLogger("databricks.sdk")


_ASCII_DIGITS_PATTERN = re.compile(r"[0-9]+")


def _is_numeric_workspace_id(value: str) -> bool:
    # Workspace IDs are never negative, so a sign is rejected (unlike Go's strconv.ParseInt). Python's int() also
    # takes signs, spaces, underscores and non-ASCII digits, so the pattern is checked first.
    return bool(_ASCII_DIGITS_PATTERN.fullmatch(value)) and int(value) <= 2**63 - 1


def _workspace_id_from_host_query(host: Optional[str]) -> Optional[str]:
    """Returns the workspace ID from ?w= or ?o= in a host URL copied from the Databricks UI, for example
    https://acme.databricks.com/?o=123. Only these two parameters route a request to a workspace; others such as
    ?workspace_id= or ?a= are ignored."""
    if not host:
        return None
    # keep_blank_values=True: like Go's url.Values.Get, only the first value of a key counts.
    query = urllib.parse.parse_qs(_parse_host(host).query, keep_blank_values=True)
    # ?w= accepts every workspace identifier format the server understands, so it is not validated. The older ?o=
    # only carries numeric IDs.
    w = query.get("w", [""])[0]
    if w:
        return w
    o = query.get("o", [""])[0]
    if o and _is_numeric_workspace_id(o):
        return o
    return None


_CLIENT_SECRET_ATTRIBUTES = ("client_secret", "azure_client_secret")


@dataclass(frozen=True)
class _SecretSource:
    """Where Config found a client secret at load time. Exactly one of env_var or config_file is set."""

    key: str
    env_var: Optional[str] = None
    config_file: Optional[str] = None
    profile: Optional[str] = None


def _read_secret_from_source(source: _SecretSource) -> Optional[str]:
    """Reads the secret that the recorded source holds now. Returns None when it is missing, empty or unreadable.

    This never changes Config: it only reports what the source says, and the caller decides what to do with it.
    """
    if source.env_var:
        return os.environ.get(source.env_var) or None
    try:
        ini_file = configparser.ConfigParser()
        ini_file.read(source.config_file)
        # Same lookup as Config's file loader: a named profile sees only its own keys, not the DEFAULT section.
        if source.profile == "DEFAULT":
            values = ini_file.defaults()
        else:
            values = ini_file._sections.get(source.profile, {})
        return values.get(source.key) or None
    except Exception as e:
        # configparser messages can quote raw lines, and those lines may hold the secret, so only the type is logged.
        logger.debug("Could not re-read %s from config file: %s", source.key, type(e).__name__)
        return None


class ConfigAttribute:
    """Configuration attribute metadata and descriptor protocols."""

    # name and transform are discovered from Config.__new__
    name: str = None
    transform: type = str
    _custom_transform = None

    def __init__(
        self, env: str = None, auth: str = None, sensitive: bool = False, transform=None, env_aliases: List[str] = None
    ):
        self.env = env
        self.auth = auth
        self.sensitive = sensitive
        self._custom_transform = transform
        self.env_aliases = env_aliases or []

    def __get__(self, cfg: "Config", owner):
        if not cfg:
            return None
        return cfg._inner.get(self.name, None)

    def __set__(self, cfg: "Config", value: object) -> None:
        cfg._inner[self.name] = self.transform(value)
        if self.name == "group_id":
            cfg._code_fields.add(self.name)
        # A programmatic assignment replaces the value, so the source it was loaded from no longer describes it.
        # Loaders assign first and record the source after, so their records survive this.
        if self.name in _CLIENT_SECRET_ATTRIBUTES:
            cfg.__dict__.get("_secret_sources", {}).pop(self.name, None)

    def __repr__(self) -> str:
        return f"<ConfigAttribute '{self.name}' {self.transform.__name__}>"


def _parse_cloud(value) -> Optional[Cloud]:
    """Parse a cloud value from string or Cloud instance; returns None for unknown or empty."""
    if value is None:
        return None
    if isinstance(value, Cloud):
        return value
    return Cloud.parse(str(value))


def _parse_scopes(value):
    """Parse scopes into a deduplicated, sorted list."""
    if value is None:
        return None
    if isinstance(value, list):
        result = sorted(set(s for s in value if s))
        return result if result else None
    if isinstance(value, str):
        parsed: list = sorted(set(s for s in re.split(r"[, ]+", value) if s))
        return parsed if parsed else None
    return None


def with_product(product: str, product_version: str):
    """[INTERNAL API] Change the product name and version used in the User-Agent header."""
    useragent.with_product(product, product_version)


def with_user_agent_extra(key: str, value: str):
    """[INTERNAL API] Add extra metadata to the User-Agent header when developing a library."""
    useragent.with_extra(key, value)


class Config:
    host: str = ConfigAttribute(env="DATABRICKS_HOST")
    account_id: str = ConfigAttribute(env="DATABRICKS_ACCOUNT_ID")
    # Workspace identifier sent on workspace-scoped API calls so unified hosts
    # can route to the right workspace. Accepts a classic numeric workspace ID
    # or another workspace identifier format that the server understands.
    workspace_id: str = ConfigAttribute(env="DATABRICKS_WORKSPACE_ID")
    group_id: str = ConfigAttribute(env="DATABRICKS_GROUP_ID")

    # Cloud provider. When set, is_aws/is_azure/is_gcp use this value directly
    # instead of inferring from hostname. Populated automatically from /.well-known/databricks-config.
    cloud: Cloud = ConfigAttribute(env="DATABRICKS_CLOUD", transform=_parse_cloud)

    # OpenID Connect discovery URL. When set, OIDC endpoints are fetched directly
    # from this URL instead of the default host-type-based well-known endpoint logic.
    discovery_url: str = ConfigAttribute(env="DATABRICKS_DISCOVERY_URL")

    # PAT token.
    token: str = ConfigAttribute(env="DATABRICKS_TOKEN", auth="pat", sensitive=True)

    # Audience for OIDC ID token source accepting an audience as a parameter.
    # For example, the GitHub action ID token source.
    token_audience: str = ConfigAttribute(env="DATABRICKS_TOKEN_AUDIENCE")

    # Environment variable for OIDC token.
    oidc_token_env: str = ConfigAttribute(env="DATABRICKS_OIDC_TOKEN_ENV", auth="env-oidc")
    # The DATABRICKS_OIDC_TOKEN_FILE alias is kept for backward compatibility.
    oidc_token_filepath: str = ConfigAttribute(
        env="DATABRICKS_OIDC_TOKEN_FILEPATH", auth="file-oidc", env_aliases=["DATABRICKS_OIDC_TOKEN_FILE"]
    )

    username: str = ConfigAttribute(env="DATABRICKS_USERNAME", auth="basic")
    password: str = ConfigAttribute(env="DATABRICKS_PASSWORD", auth="basic", sensitive=True)

    client_id: str = ConfigAttribute(env="DATABRICKS_CLIENT_ID", auth="oauth")
    client_secret: str = ConfigAttribute(env="DATABRICKS_CLIENT_SECRET", auth="oauth", sensitive=True)
    profile: str = ConfigAttribute(env="DATABRICKS_CONFIG_PROFILE")
    config_file: str = ConfigAttribute(env="DATABRICKS_CONFIG_FILE")
    google_service_account: str = ConfigAttribute(env="DATABRICKS_GOOGLE_SERVICE_ACCOUNT", auth="google")
    google_credentials: str = ConfigAttribute(env="GOOGLE_CREDENTIALS", auth="google", sensitive=True)
    azure_workspace_resource_id: str = ConfigAttribute(env="DATABRICKS_AZURE_RESOURCE_ID", auth="azure")
    azure_use_msi: bool = ConfigAttribute(env="ARM_USE_MSI", auth="azure")
    azure_client_secret: str = ConfigAttribute(env="ARM_CLIENT_SECRET", auth="azure", sensitive=True)
    azure_client_id: str = ConfigAttribute(env="ARM_CLIENT_ID", auth="azure")
    azure_tenant_id: str = ConfigAttribute(env="ARM_TENANT_ID", auth="azure")
    azure_environment: str = ConfigAttribute(env="ARM_ENVIRONMENT")
    databricks_cli_path: str = ConfigAttribute(env="DATABRICKS_CLI_PATH")
    auth_type: str = ConfigAttribute(env="DATABRICKS_AUTH_TYPE")
    cluster_id: str = ConfigAttribute(env="DATABRICKS_CLUSTER_ID")
    warehouse_id: str = ConfigAttribute(env="DATABRICKS_WAREHOUSE_ID")
    serverless_compute_id: str = ConfigAttribute(env="DATABRICKS_SERVERLESS_COMPUTE_ID")
    skip_verify: bool = ConfigAttribute()
    http_timeout_seconds: float = ConfigAttribute()
    debug_truncate_bytes: int = ConfigAttribute(env="DATABRICKS_DEBUG_TRUNCATE_BYTES")
    debug_headers: bool = ConfigAttribute(env="DATABRICKS_DEBUG_HEADERS")
    rate_limit: int = ConfigAttribute(env="DATABRICKS_RATE_LIMIT")
    retry_timeout_seconds: int = ConfigAttribute()
    metadata_service_url = ConfigAttribute(
        env="DATABRICKS_METADATA_SERVICE_URL",
        auth="metadata-service",
        sensitive=True,
    )
    max_connection_pools: int = ConfigAttribute()
    max_connections_per_pool: int = ConfigAttribute()
    databricks_environment: Optional[DatabricksEnvironment] = None

    disable_async_token_refresh: bool = ConfigAttribute(env="DATABRICKS_DISABLE_ASYNC_TOKEN_REFRESH")

    disable_experimental_files_api_client: bool = ConfigAttribute(
        env="DATABRICKS_DISABLE_EXPERIMENTAL_FILES_API_CLIENT"
    )

    scopes: list = ConfigAttribute(transform=_parse_scopes)
    authorization_details: str = ConfigAttribute()

    # disable_oauth_refresh_token controls whether a refresh token should be requested
    # during the U2M authentication flow (default to false).
    disable_oauth_refresh_token: bool = ConfigAttribute(env="DATABRICKS_DISABLE_OAUTH_REFRESH_TOKEN")

    files_ext_client_download_streaming_chunk_size: int = 2 * 1024 * 1024  # 2 MiB

    # When downloading a file, the maximum number of attempts to retry downloading the whole file. Default is no limit.
    files_ext_client_download_max_total_recovers: Optional[int] = None

    # When downloading a file, the maximum number of attempts to retry downloading from the same offset without progressing.
    # This is to avoid infinite retrying when the download is not making any progress. Default is 1.
    files_ext_client_download_max_total_recovers_without_progressing = 1

    # File multipart upload/download parameters
    # ----------------------

    # Minimal input stream size (bytes) to use multipart uploads.
    # For small files it's more efficient to make one single-shot upload request.
    # When uploading a file, SDK will initially buffer this many bytes from input stream.
    # This parameter can be less or bigger than multipart_upload_chunk_size.
    files_ext_multipart_upload_min_stream_size: int = 50 * 1024 * 1024

    # Maximum number of presigned URLs that can be requested at a time.
    #
    # The more URLs we request at once, the higher chance is that some of the URLs will expire
    # before we get to use it. We discover the presigned URL is expired *after* sending the
    # input stream partition to the server. So to retry the upload of this partition we must rewind
    # the stream back. In case of a non-seekable stream we cannot rewind, so we'll abort
    # the upload. To reduce the chance of this, we're requesting presigned URLs one by one
    # and using them immediately.
    files_ext_multipart_upload_batch_url_count: int = 1

    # Size of the chunk to use for multipart uploads & downloads.
    #
    # The smaller chunk is, the less chance for network errors (or URL get expired),
    # but the more requests we'll make.
    # For AWS, minimum is 5Mb: https://docs.aws.amazon.com/AmazonS3/latest/userguide/qfacts.html
    # For GCP, minimum is 256 KiB (and also recommended multiple is 256 KiB)
    # boto uses 8Mb: https://boto3.amazonaws.com/v1/documentation/api/latest/reference/customizations/s3.html#boto3.s3.transfer.TransferConfig
    files_ext_multipart_upload_default_part_size: int = 10 * 1024 * 1024  # 10 MiB

    # List of multipart upload part sizes that can be automatically selected
    files_ext_multipart_upload_part_size_options: List[int] = [
        10 * 1024 * 1024,  # 10 MiB
        20 * 1024 * 1024,  # 20 MiB
        50 * 1024 * 1024,  # 50 MiB
        100 * 1024 * 1024,  # 100 MiB
        200 * 1024 * 1024,  # 200 MiB
        500 * 1024 * 1024,  # 500 MiB
        1 * 1024 * 1024 * 1024,  # 1 GiB
        2 * 1024 * 1024 * 1024,  # 2 GiB
        4 * 1024 * 1024 * 1024,  # 4 GiB
    ]

    # Maximum size of a single part in multipart upload.
    # For AWS, maximum is 5 GiB: https://docs.aws.amazon.com/AmazonS3/latest/userguide/qfacts.html
    # For Azure, maximum is 4 GiB: https://learn.microsoft.com/en-us/rest/api/storageservices/put-block
    # For CloudFlare R2, maximum is 5 GiB: https://developers.cloudflare.com/r2/objects/multipart-objects/
    files_ext_multipart_upload_max_part_size: int = 4 * 1024 * 1024 * 1024  # 4 GiB

    # Default parallel multipart upload concurrency. Set to 10 because of the experiment results show that it
    # gives good performance result.
    files_ext_multipart_upload_default_parallelism: int = 10

    # The expiration duration for presigned URLs used in multipart uploads and downloads.
    # The client will request new presigned URLs if the previous one is expired. The duration should be long enough
    # to complete the upload or download of a single part.
    files_ext_multipart_upload_url_expiration_duration: datetime.timedelta = datetime.timedelta(hours=1)
    files_ext_presigned_download_url_expiration_duration: datetime.timedelta = datetime.timedelta(hours=1)

    # When downloading a file in parallel, how many worker threads to use.
    files_ext_parallel_download_default_parallelism: int = 10

    # When downloading a file, if the file size is smaller than this threshold,
    # We'll use a single-threaded download even if the parallel download is enabled.
    files_ext_parallel_download_min_file_size: int = 50 * 1024 * 1024  # 50 MiB

    # Default chunk size to use when downloading a file in parallel. Not effective for single threaded download.
    files_ext_parallel_download_default_part_size: int = 10 * 1024 * 1024  # 10 MiB

    # This is not a "wall time" cutoff for the whole upload request,
    # but a maximum time between consecutive data reception events (even 1 byte) from the server
    files_ext_network_transfer_inactivity_timeout_seconds: float = 60

    # Cap on the number of custom retries during multipart uploads, when an upload part URL is expired and new
    # upload URLs must be requested to continue the upload. Standard SDK retries (capped by the
    # `retry_timeout_seconds` option) are not used in this case.
    files_ext_multipart_upload_max_retries = 3

    # Cap on the number of custom retries during parallel downloads.
    files_ext_parallel_download_max_retries = 3

    # Maximum number of retry attempts for FilesExt cloud API operations.
    # This works in conjunction with retry_timeout_seconds - whichever limit
    # is hit first will stop the retry loop.
    experimental_files_ext_cloud_api_max_retries: int = 3

    # Deprecated and unused: the storage proxy is used when the workspace lists it, see
    # experimental_files_ext_enable_endpoints_api.
    experimental_files_ext_enable_storage_proxy: bool = False

    # Whether to ask the workspace which endpoints to use for file transfers (GET /api/2.0/fs/endpoints).
    # When disabled, or when the server cannot answer, the SDK uses a built-in order: presigned URLs, then
    # Files API 2.0 on the workspace host.
    experimental_files_ext_enable_endpoints_api: bool = True

    def __init__(
        self,
        *,
        # Deprecated. Use credentials_strategy instead.
        credentials_provider: Optional[CredentialsStrategy] = None,
        credentials_strategy: Optional[CredentialsStrategy] = None,
        product=None,
        product_version=None,
        clock: Optional[Clock] = None,
        custom_headers: Optional[Dict[str, str]] = None,
        http_adapter: Optional[requests.adapters.BaseAdapter] = None,
        **kwargs,
    ):
        """Initialize a Config object.

        Args:
            credentials_provider: (Deprecated) Use credentials_strategy instead.
            credentials_strategy: Custom credentials strategy for authentication.
            product: Product name for User-Agent header.
            product_version: Product version for User-Agent header.
            clock: Clock instance for time-related operations.
            custom_headers: Optional dictionary of custom HTTP headers to include in all API requests.
                These headers will be automatically added to every request made by the client.
                Request-specific headers passed to individual API calls will override these custom headers
                if there is a conflict. Example: {"X-Request-ID": "123", "X-Custom-Header": "value"}
            http_adapter: Optional requests transport adapter for HTTP and HTTPS API requests and host
                metadata discovery. Authentication and SDK retries still apply. The adapter may be shared
                by multiple sessions; the caller owns its lifetime. OAuth token requests use their own transport.
            **kwargs: Additional configuration parameters.
        """
        self._header_factory = None
        self._inner = {}
        # Group provenance follows _inner when configurations are copied.
        self._code_fields: set[str] = set()
        # Constructor arguments are not recorded, so a secret passed in code is never reloaded.
        self._secret_sources: Dict[str, _SecretSource] = {}
        self._user_agent_other_info = []
        self._custom_headers = custom_headers or {}
        self.http_adapter = http_adapter
        if credentials_strategy and credentials_provider:
            raise ValueError("When providing `credentials_strategy` field, `credential_provider` cannot be specified.")
        if credentials_provider:
            logger.warning("parameter 'credentials_provider' is deprecated. Use 'credentials_strategy' instead.")
        self._credentials_strategy = next(
            s
            for s in [
                credentials_strategy,
                credentials_provider,
                DefaultCredentials(),
            ]
            if s is not None
        )
        if "databricks_environment" in kwargs:
            self.databricks_environment = kwargs["databricks_environment"]
            del kwargs["databricks_environment"]
        self._clock = clock if clock is not None else RealClock()
        try:
            self._set_inner_config(kwargs)
            self._load_from_env()
            self._known_file_config_loader()
            # Read before _fix_host_if_needed removes the query, and use it last so that every other source wins.
            host_query_workspace_id = _workspace_id_from_host_query(self.host)
            self._fix_host_if_needed()
            self._resolve_host_metadata()
            self._fall_back_to_host_query_workspace_id(host_query_workspace_id)
            self._validate()
            self.init_auth()
            self._init_product(product, product_version)
        except ValueError as e:
            message = self.wrap_debug_info(str(e))
            raise ValueError(message) from e

    def oauth_token(self) -> Token:
        """Returns the OAuth token from the current credential provider.

        This method only works when using OAuth-based authentication methods.
        If the current credential provider is an OAuthCredentialsProvider, it reuses
        the existing provider. Otherwise, it raises a ValueError indicating that
        OAuth tokens are not available for the current authentication method.
        """
        if isinstance(self._header_factory, OAuthCredentialsProvider):
            return self._header_factory.oauth_token()
        raise ValueError(
            f"OAuth tokens are not available for {self.auth_type} authentication. "
            f"Use an OAuth-based authentication method to access OAuth tokens."
        )

    def wrap_debug_info(self, message: str) -> str:
        debug_string = self.debug_string()
        if debug_string:
            message = f"{message.rstrip('.')}. {debug_string}"
        return message

    @staticmethod
    def parse_dsn(dsn: str) -> "Config":
        uri = urllib.parse.urlparse(dsn)
        if uri.scheme != "databricks":
            raise ValueError(f"Expected databricks:// scheme, got {uri.scheme}://")
        kwargs = {"host": f"https://{uri.hostname}"}
        if uri.username:
            kwargs["username"] = uri.username
        if uri.password:
            kwargs["password"] = uri.password
        query = dict(urllib.parse.parse_qsl(uri.query))
        for attr in Config.attributes():
            if attr.name not in query:
                continue
            kwargs[attr.name] = query[attr.name]
        return Config(**kwargs)

    def authenticate(self) -> Dict[str, str]:
        """Returns a list of fresh authentication headers"""
        return self._header_factory()

    def as_dict(self) -> dict:
        return self._inner

    def _get_azure_environment_name(self) -> str:
        if not self.azure_environment:
            return "PUBLIC"
        env = self.azure_environment.upper()
        # Compatibility with older versions of the SDK that allowed users to specify AzurePublicCloud or AzureChinaCloud
        if env.startswith("AZURE"):
            env = env[len("AZURE") :]
        if env.endswith("CLOUD"):
            env = env[: -len("CLOUD")]
        return env

    @property
    def environment(self) -> DatabricksEnvironment:
        """Returns the environment based on configuration."""
        if self.databricks_environment:
            return self.databricks_environment
        if not self.host and self.azure_workspace_resource_id:
            azure_env = self._get_azure_environment_name()
            for environment in ALL_ENVS:
                if environment.cloud != Cloud.AZURE:
                    continue
                if environment.azure_environment.name != azure_env:
                    continue
                if environment.dns_zone.startswith(".dev") or environment.dns_zone.startswith(".staging"):
                    continue
                return environment
        return get_environment_for_hostname(self.host)

    @property
    def is_azure(self) -> bool:
        if self.azure_workspace_resource_id:
            return True
        if self.cloud:
            return self.cloud == Cloud.AZURE
        return self.environment.cloud == Cloud.AZURE

    @property
    def is_gcp(self) -> bool:
        if self.cloud:
            return self.cloud == Cloud.GCP
        return self.environment.cloud == Cloud.GCP

    @property
    def is_aws(self) -> bool:
        if self.cloud:
            return self.cloud == Cloud.AWS
        return self.environment.cloud == Cloud.AWS

    @property
    def host_type(self) -> HostType:
        """
        [DEPRECATED]
        Host type and client type are deprecated. Some hosts can now support both workspace and account APIs.
        This method returns the HostType based on the host pattern, which is not accurate.
        For example, a unified host can support both workspace and account APIs, but WORKSPACE is returned.

        This method still returns the correct value for legacy hosts which only support either workspace or account APIs.
        """
        if not self.host:
            return HostType.WORKSPACE

        # Check for accounts host pattern
        if self.host.startswith("https://accounts.") or self.host.startswith("https://accounts-dod."):
            return HostType.ACCOUNTS

        return HostType.WORKSPACE

    @property
    def client_type(self) -> ClientType:
        """
        [DEPRECATED]
        Host type and client type are deprecated. Some hosts can now support both workspace and account APIs.
        This method returns the ClientType based on the host pattern, which is not accurate.
        For example, a unified host can support both workspace and account APIs, but WORKSPACE is returned.

        This method still returns the correct value for legacy hosts which only support either workspace or account APIs.
        """
        host_type = self.host_type

        if host_type == HostType.ACCOUNTS:
            return ClientType.ACCOUNT

        if host_type == HostType.WORKSPACE:
            return ClientType.WORKSPACE

        # Default to workspace for backward compatibility
        return ClientType.WORKSPACE

    @property
    def is_account_client(self) -> bool:
        """[Deprecated]
        Host type and client type are deprecated. Some hosts can now support both workspace and account APIs.
        This method returns True if the host is an accounts host, which is not accurate.
        For example, a unified host can support both workspace and account APIs, but False is returned.

        This method still returns the correct value for legacy hosts which only support either workspace or account APIs.
        """
        if not self.host:
            return False
        return self.host.startswith("https://accounts.") or self.host.startswith("https://accounts-dod.")

    @property
    def arm_environment(self) -> AzureEnvironment:
        return self.environment.azure_environment

    @property
    def effective_azure_login_app_id(self):
        return self.environment.azure_application_id

    @property
    def hostname(self) -> str:
        url = urllib.parse.urlparse(self.host)
        return url.netloc

    @property
    def is_any_auth_configured(self) -> bool:
        for attr in Config.attributes():
            if not attr.auth:
                continue
            value = self._inner.get(attr.name, None)
            if value:
                return True
        return False

    @property
    def user_agent(self):
        """Returns User-Agent header used by this SDK"""

        # global user agent includes SDK version, product name & version, platform info,
        # and global extra info. Config can have specific extra info associated with it,
        # such as an override product, auth type, and other user-defined information.
        return useragent.to_string(
            self._product_info,
            [("auth", self.auth_type)] + self._user_agent_other_info,
        )

    @property
    def _upstream_user_agent(self) -> str:
        return " ".join(f"{k}/{v}" for k, v in useragent._get_upstream_user_agent_info())

    def with_user_agent_extra(self, key: str, value: str) -> "Config":
        self._user_agent_other_info.append((key, value))
        return self

    @property
    def databricks_oidc_endpoints(self) -> Optional[OidcEndpoints]:
        """Get OIDC endpoints for Databricks OAuth.

        If discovery_url is set, OIDC endpoints are fetched directly from it. Otherwise
        falls back to the host-type-based well-known endpoint logic.

        Note: This method does NOT return Azure Entra ID endpoints. For Azure authentication,
        use get_azure_entra_id_workspace_endpoints() directly.

        Returns:
            OidcEndpoints for Databricks OAuth, or None if host is not configured.
        """
        self._fix_host_if_needed()
        if not self.host:
            return None

        return get_endpoints_from_url(self.discovery_url)

    @property
    def oidc_endpoints(self) -> Optional[OidcEndpoints]:
        """[DEPRECATED] Get OIDC endpoints with automatic Azure detection (deprecated).

        This method incorrectly returns Azure OIDC endpoints when azure_client_id
        is set, even for Databricks OAuth flows that don't use Azure authentication. This caused
        bugs where Databricks M2M OAuth would fail when ARM_CLIENT_ID was set for other purposes.

        Use instead:
        - databricks_oidc_endpoints: For Databricks OAuth (oauth-m2m, external-browser, etc.)
        - get_azure_entra_id_workspace_endpoints(): For Azure Entra ID authentication

        Returns:
            OidcEndpoints (Azure or Databricks depending on config), or None if host is not configured.
        """
        self._fix_host_if_needed()
        if not self.host:
            return None
        if self.is_azure and self.azure_client_id:
            return get_azure_entra_id_workspace_endpoints(self.host)
        return self.databricks_oidc_endpoints

    def debug_string(self) -> str:
        """Returns log-friendly representation of configured attributes"""
        buf = []
        attrs_used = []
        envs_used = []
        for attr in Config.attributes():
            if attr.env and os.environ.get(attr.env):
                envs_used.append(attr.env)
            else:
                for alias in attr.env_aliases:
                    if os.environ.get(alias):
                        envs_used.append(alias)
                        break
            value = getattr(self, attr.name)
            if not value:
                continue
            safe = "***" if attr.sensitive else f"{value}"
            attrs_used.append(f"{attr.name}={safe}")
        if attrs_used:
            buf.append(f"Config: {', '.join(attrs_used)}")
        if envs_used:
            buf.append(f"Env: {', '.join(envs_used)}")
        return ". ".join(buf)

    def to_dict(self) -> Dict[str, any]:
        return self._inner

    @property
    def sql_http_path(self) -> Optional[str]:
        """(Experimental) Return HTTP path for SQL Drivers.

        If `cluster_id` or `warehouse_id` are configured, return a valid HTTP Path argument
        used in construction of JDBC/ODBC DSN string.

        See https://docs.databricks.com/integrations/jdbc-odbc-bi.html
        """
        if (not self.cluster_id) and (not self.warehouse_id):
            return None
        if self.cluster_id and self.warehouse_id:
            raise ValueError("cannot have both cluster_id and warehouse_id")
        headers = self.authenticate()
        headers["User-Agent"] = f"{self.user_agent} sdk-feature/sql-http-path"
        if self.cluster_id:
            response = requests.get(f"{self.host}/api/2.0/preview/scim/v2/Me", headers=headers)
            # get workspace ID from the response header
            workspace_id = response.headers.get("x-databricks-org-id")
            return f"sql/protocolv1/o/{workspace_id}/{self.cluster_id}"
        if self.warehouse_id:
            return f"/sql/1.0/warehouses/{self.warehouse_id}"

    @property
    def clock(self) -> Clock:
        return self._clock

    @classmethod
    def attributes(cls) -> Iterable[ConfigAttribute]:
        """Returns a list of Databricks SDK configuration metadata"""
        if hasattr(cls, "_attributes"):
            return cls._attributes
        import inspect

        anno = inspect.get_annotations(cls)
        attrs = []
        for name, v in cls.__dict__.items():
            if type(v) is not ConfigAttribute:
                continue
            v.name = name
            v.transform = v._custom_transform if v._custom_transform else anno.get(name, str)
            attrs.append(v)
        cls._attributes = attrs
        return cls._attributes

    def _secret_reader(self, attr_name: str) -> Optional[Callable[[], Optional[str]]]:
        """Returns a callable that reads the current value of a client secret from the source Config loaded it
        from, or None when Config did not load it from a source (for example, it was passed to the constructor).
        The callable never changes Config."""
        source = self.__dict__.get("_secret_sources", {}).get(attr_name)
        if source is None:
            return None
        return lambda: _read_secret_from_source(source)

    def _record_secret_source(self, attr_name: str, source: _SecretSource) -> None:
        # setdefault: subclasses or copies may reach this before __init__ has created the dict.
        self.__dict__.setdefault("_secret_sources", {})[attr_name] = source

    def _resolve_host_metadata(self) -> None:
        """Populate missing config fields from the host's
        /.well-known/databricks-config discovery endpoint.

        Fills in account_id, workspace_id, and discovery_url (derived from oidc_endpoint,
        with any {account_id} placeholder substituted) if not already set.
        """
        if not self.host:
            return
        # Host metadata is a best-effort discovery probe that falls back to the
        # explicit configuration below on any failure. Build its client from the
        # configured timeouts: otherwise it uses the default 300s retry budget,
        # which blocks Config() initialization for ~5 minutes when the host is
        # unreachable.
        client = _BaseClient(
            retry_timeout_seconds=self.retry_timeout_seconds,
            http_timeout_seconds=self.http_timeout_seconds,
            http_adapter=self.http_adapter,
        )
        try:
            meta = get_host_metadata(self.host, client=client)
        except Exception as e:
            logger.warning(
                f"Failed to automatically resolve config from host metadata: {e}. Falling back to explicit user provided configuration."
            )
            return
        if not self.account_id and meta.account_id:
            logger.debug(f"Resolved account_id from host metadata: {meta.account_id}")
            self.account_id = meta.account_id
        if not self.workspace_id and meta.workspace_id:
            logger.debug(f"Resolved workspace_id from host metadata: {meta.workspace_id}")
            self.workspace_id = meta.workspace_id
        if not self.discovery_url and meta.oidc_endpoint:
            if "{account_id}" in meta.oidc_endpoint and not self.account_id:
                raise ValueError("account_id is required to resolve discovery_url from host metadata")
            # Metadata oidc_endpoint is the root for OIDC. Append the well-known path to form the full discovery URL.
            base = meta.oidc_endpoint.replace("{account_id}", self.account_id or "").rstrip("/")
            self.discovery_url = f"{base}/.well-known/oauth-authorization-server"
            logger.debug(f"Resolved discovery_url from host metadata: {self.discovery_url}")
        if not self.cloud and meta.cloud:
            logger.debug(f"Resolved cloud from host metadata: {meta.cloud.value}")
            self.cloud = meta.cloud
        if not self.token_audience and meta.token_federation_default_oidc_audiences:
            audience = meta.token_federation_default_oidc_audiences[0]
            logger.debug(
                f"Resolved token_audience from host metadata token_federation_default_oidc_audiences: {audience}"
            )
            self.token_audience = audience
        # Account hosts use account_id as the OIDC token audience instead of the token endpoint.
        # This is a special case: when the metadata has no workspace_id, the host is acting as an
        # account-level endpoint and the audience must be scoped to the account.
        if not self.token_audience and not meta.workspace_id and self.account_id:
            logger.debug(f"Setting token_audience to account_id for account host: {self.account_id}")
            self.token_audience = self.account_id

    def _fix_host_if_needed(self):
        updated_host = _fix_host_if_needed(self.host)
        if updated_host:
            self.host = updated_host

    def _fall_back_to_host_query_workspace_id(self, workspace_id: Optional[str]):
        # Arguments, env vars, the config file and host metadata all take precedence over the host query.
        if workspace_id and not self.workspace_id:
            logger.debug(f"Resolved workspace_id from host query: {workspace_id}")
            self.workspace_id = workspace_id

    def load_azure_tenant_id(self):
        """[Internal] Load the Azure tenant ID from the Azure Databricks login page.

        If the tenant ID is already set, this method does nothing."""
        if self.azure_tenant_id is not None or self.host is None:
            return
        login_url = f"{self.host}/aad/auth"
        logger.debug(f"Loading tenant ID from {login_url}")
        resp = requests.get(login_url, allow_redirects=False)
        if resp.status_code // 100 != 3:
            logger.debug(f"Failed to get tenant ID from {login_url}: expected status code 3xx, got {resp.status_code}")
            return
        entra_id_endpoint = resp.headers.get("Location")
        if entra_id_endpoint is None:
            logger.debug(f"No Location header in response from {login_url}")
            return
        # The Location header has the following form: https://login.microsoftonline.com/<tenant-id>/oauth2/authorize?...
        # The domain may change depending on the Azure cloud (e.g. login.microsoftonline.us for US Government cloud).
        url = urllib.parse.urlparse(entra_id_endpoint)
        path_segments = url.path.split("/")
        if len(path_segments) < 2:
            logger.debug(f"Invalid path in Location header: {url.path}")
            return
        self.azure_tenant_id = path_segments[1]
        logger.debug(f"Loaded tenant ID: {self.azure_tenant_id}")

    def _set_inner_config(self, keyword_args: Dict[str, any]):
        for attr in self.attributes():
            if attr.name not in keyword_args:
                continue
            if keyword_args.get(attr.name, None) is None:
                continue
            self.__setattr__(attr.name, keyword_args[attr.name])

    def _load_from_env(self):
        found = False
        for attr in self.attributes():
            if not attr.env:
                continue
            if attr.name in self._inner:
                continue
            env_var = attr.env
            value = os.environ.get(attr.env)
            if not value:
                for alias in attr.env_aliases:
                    value = os.environ.get(alias)
                    if value:
                        env_var = alias
                        break
            if not value:
                continue
            self.__setattr__(attr.name, value)
            if attr.name == "group_id":
                self._code_fields.discard(attr.name)
            if attr.name in _CLIENT_SECRET_ATTRIBUTES:
                self._record_secret_source(attr.name, _SecretSource(key=attr.name, env_var=env_var))
            found = True
        if found:
            logger.debug("Loaded from environment")

    @staticmethod
    def _resolve_profile(requested_profile, ini_file):
        """Resolve which profile to load from the config file.

        Returns (profile_name, is_fallback):
          - If requested_profile is set explicitly, returns it with is_fallback=False.
          - If [__settings__].default_profile is set, returns it with is_fallback=False.
          - If [DEFAULT] has keys, returns "DEFAULT" with is_fallback=True.
          - Otherwise returns (None, True) to signal no config is available.

        Raises ValueError if the resolved profile is the reserved __settings__ section.
        """
        _SETTINGS_SECTION = "__settings__"

        if requested_profile is not None:
            if requested_profile == _SETTINGS_SECTION:
                raise ValueError(f"{_SETTINGS_SECTION} is a reserved section name and cannot be used as a profile")
            return requested_profile, False

        settings = ini_file._sections.get(_SETTINGS_SECTION, {})
        default_profile = settings.get("default_profile", "").strip()
        if default_profile:
            if default_profile == _SETTINGS_SECTION:
                raise ValueError(f"{_SETTINGS_SECTION} is a reserved section name and cannot be used as a profile")
            return default_profile, False

        if ini_file.defaults():
            return "DEFAULT", True

        return None, True

    def _known_file_config_loader(self):
        if not self.profile and (self.is_any_auth_configured or self.host or self.azure_workspace_resource_id):
            # skip loading configuration file if there's any auth configured
            # directly as part of the Config() constructor.
            return
        config_file = self.config_file
        if not config_file:
            config_file = "~/.databrickscfg"
        config_path = pathlib.Path(config_file).expanduser()
        if not config_path.exists():
            logger.debug("%s does not exist", config_path)
            return
        ini_file = configparser.ConfigParser()
        ini_file.read(config_path)
        # In Go SDK, we skip merging the profile with DEFAULT section, though Python's ConfigParser.items()
        # is returning profile key-value pairs _including those from DEFAULT_. This is not what we expect
        # from Unified Auth test suite at the moment. Hence, the private variable access.
        # See: https://docs.python.org/3/library/configparser.html#mapping-protocol-access
        profile, is_fallback = self._resolve_profile(self.profile, ini_file)
        if profile is None:
            logger.debug(f"{config_path} has no DEFAULT profile configured")
            return
        profiles = {name: values for name, values in ini_file._sections.items()}
        profiles.pop("__settings__", None)
        if ini_file.defaults():
            profiles["DEFAULT"] = ini_file.defaults()
        if profile not in profiles:
            if is_fallback:
                logger.debug(f"{config_path} has no {profile} profile configured")
                return
            raise ValueError(f"resolve: {config_path} has no {profile} profile configured")
        raw_config = profiles[profile]
        logger.info(f"loading {profile} profile from {config_file}: {', '.join(raw_config.keys())}")
        for k, v in raw_config.items():
            if k in self._inner:
                # don't overwrite a value previously set
                continue
            self.__setattr__(k, v)
            if k == "group_id":
                self._code_fields.discard(k)
            if k in _CLIENT_SECRET_ATTRIBUTES:
                # Absolute but not resolved: a relative path must keep pointing at the file that was loaded, even
                # after the working directory changes, and a symlink must keep its own name.
                self._record_secret_source(
                    k, _SecretSource(key=k, config_file=str(config_path.absolute()), profile=profile)
                )
        if not is_fallback:
            self.profile = profile

    def _validate(self):
        auths_used = set()
        for attr in Config.attributes():
            if attr.name not in self._inner:
                continue
            if not attr.auth:
                continue
            auths_used.add(attr.auth)
        if len(auths_used) <= 1:
            return
        if self.auth_type:
            # client has auth preference set
            return
        names = " and ".join(sorted(auths_used))
        raise ValueError(f"validate: more than one authorization method configured: {names}")

    def init_auth(self):
        try:
            self._header_factory = self._credentials_strategy(self)
            self.auth_type = self._credentials_strategy.auth_type()
            if not self._header_factory:
                raise ValueError("not configured")
        except ValueError as e:
            raise ValueError(f"{self._credentials_strategy.auth_type()} auth: {e}") from e

    def _init_product(self, product, product_version):
        if product is not None or product_version is not None:
            default_product, default_version = useragent.product()
            self._product_info = (
                product or default_product,
                product_version or default_version,
            )
        else:
            self._product_info = None

    def get_scopes(self) -> list:
        """Get OAuth scopes with proper defaulting.

        Returns ["all-apis"] if no scopes configured.
        This is the single source of truth for scope defaulting across all OAuth methods.
        """
        return self.scopes if self.scopes else ["all-apis"]

    def get_scopes_as_string(self) -> str:
        """Get OAuth scopes as a space-separated string.

        Returns "all-apis" if no scopes configured.
        """
        return " ".join(self.get_scopes())

    def __repr__(self):
        return f"<{self.debug_string()}>"

    def copy(self):
        """Creates a copy of the config object.
        All the copies share most of their internal state (ie, shared reference to fields such as credential_provider).
        Copies have their own instances of the following fields
            - `_user_agent_other_info`
            - `_secret_sources`, so assigning a secret on a copy does not forget where the original loaded it from
        """
        cpy: Config = copy.copy(self)
        cpy._user_agent_other_info = copy.deepcopy(self._user_agent_other_info)
        cpy._secret_sources = dict(self.__dict__.get("_secret_sources", {}))
        return cpy

    def deep_copy(self):
        """Creates a deep copy of the config object."""
        return copy.deepcopy(self)
