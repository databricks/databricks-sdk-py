import abc
import base64
import dataclasses
import functools
import io
import json
import logging
import os
import pathlib
import platform
import subprocess
import sys
import threading
import time
from datetime import datetime
from typing import TYPE_CHECKING, Any, Callable, Dict, List, Optional, Tuple, Union

import google.auth  # type: ignore
import requests
from google.auth import impersonated_credentials  # type: ignore
from google.auth.transport.requests import Request  # type: ignore
from google.oauth2 import service_account  # type: ignore

from databricks.sdk.oauth import get_azure_entra_id_workspace_endpoints

from . import azure, oauth, oidc, oidc_token_supplier
from .client_types import ClientType

if TYPE_CHECKING:
    from .config import Config

CredentialsProvider = Callable[[], Dict[str, str]]

logger = logging.getLogger("databricks.sdk")


class OAuthCredentialsProvider:
    """OAuthCredentialsProvider is a type of CredentialsProvider which exposes OAuth tokens."""

    def __init__(
        self,
        credentials_provider: CredentialsProvider,
        token_provider: Callable[[], oauth.Token],
    ):
        self._credentials_provider = credentials_provider
        self._token_provider = token_provider

    def __call__(self) -> Dict[str, str]:
        return self._credentials_provider()

    def oauth_token(self) -> oauth.Token:
        return self._token_provider()


class CredentialsStrategy(abc.ABC):
    """CredentialsProvider is the protocol (call-side interface)
    for authenticating requests to Databricks REST APIs"""

    @abc.abstractmethod
    def auth_type(self) -> str: ...

    @abc.abstractmethod
    def __call__(self, cfg: "Config") -> CredentialsProvider: ...


class OauthCredentialsStrategy(CredentialsStrategy):
    """OauthCredentialsProvider is a CredentialsProvider which
    supports Oauth tokens"""

    def __init__(
        self,
        auth_type: str,
        headers_provider: Callable[["Config"], OAuthCredentialsProvider],
    ):
        self._headers_provider = headers_provider
        self._auth_type = auth_type

    def auth_type(self) -> str:
        return self._auth_type

    def __call__(self, cfg: "Config") -> OAuthCredentialsProvider:
        return self._headers_provider(cfg)

    def oauth_token(self, cfg: "Config") -> oauth.Token:
        return self._headers_provider(cfg).oauth_token()


def _unsupported_group_role_assumption(auth_type: str) -> ValueError:
    return ValueError(
        f'auth type "{auth_type}" does not support group role assumption. Use Databricks OAuth authentication'
    )


def credentials_strategy(name: str, require: List[str], supports_group: Optional[bool] = None):
    """Given the function that receives a Config and returns RequestVisitor,
    create CredentialsProvider with a given name and required configuration
    attribute names to be present for this function to be called."""

    def inner(
        func: Callable[["Config"], CredentialsProvider],
    ) -> CredentialsStrategy:
        @functools.wraps(func)
        def wrapper(cfg: "Config") -> Optional[CredentialsProvider]:
            if cfg.group_id and supports_group is False:
                # Explicit auth has no fallback, so report why the requested strategy cannot be used.
                # Default auth is a discovery chain, so decline and let it find a group-capable strategy.
                if cfg.auth_type == name:
                    raise _unsupported_group_role_assumption(name)
                return None
            for attr in require:
                if not getattr(cfg, attr):
                    return None
            return func(cfg)

        wrapper.auth_type = lambda: name
        return wrapper

    return inner


def oauth_credentials_strategy(name: str, require: List[str], supports_group: Optional[bool] = None):
    """Given the function that receives a Config and returns an OauthHeaderFactory,
    create an OauthCredentialsProvider with a given name and required configuration
    attribute names to be present for this function to be called.

    Args:
        name: The name of the authentication strategy
        require: List of config attributes that must be present
    """

    def inner(
        func: Callable[["Config"], OAuthCredentialsProvider],
    ) -> OauthCredentialsStrategy:
        @functools.wraps(func)
        def wrapper(cfg: "Config") -> Optional[OAuthCredentialsProvider]:
            if cfg.group_id and supports_group is False:
                # Explicit auth has no fallback, so report why the requested strategy cannot be used.
                # Default auth is a discovery chain, so decline and let it find a group-capable strategy.
                if cfg.auth_type == name:
                    raise _unsupported_group_role_assumption(name)
                return None
            for attr in require:
                if not getattr(cfg, attr):
                    return None
            return func(cfg)

        return OauthCredentialsStrategy(name, wrapper)

    return inner


@credentials_strategy("basic", ["host", "username", "password"], supports_group=False)
def basic_auth(cfg: "Config") -> CredentialsProvider:
    """Given username and password, add base64-encoded Basic credentials"""
    encoded = base64.b64encode(f"{cfg.username}:{cfg.password}".encode()).decode()
    static_credentials = {"Authorization": f"Basic {encoded}"}

    def inner() -> Dict[str, str]:
        return static_credentials

    return inner


@credentials_strategy("pat", ["host", "token"], supports_group=False)
def pat_auth(cfg: "Config") -> CredentialsProvider:
    """Adds Databricks Personal Access Token to every request"""
    static_credentials = {"Authorization": f"Bearer {cfg.token}"}

    def inner() -> Dict[str, str]:
        return static_credentials

    return inner


def _runtime_native_auth(cfg: "Config") -> Optional[CredentialsProvider]:
    if "DATABRICKS_RUNTIME_VERSION" not in os.environ:
        return None

    # This import MUST be after the "DATABRICKS_RUNTIME_VERSION" check
    # above, so that we are not throwing import errors when not in
    # runtime and no config variables are set.
    from databricks.sdk.runtime import (
        init_runtime_legacy_auth,
        init_runtime_native_auth,
        init_runtime_native_unified,
        init_runtime_repl_auth,
    )

    # Try the unified provider first (returns host, account_id, workspace_id, inner).
    if init_runtime_native_unified is not None:
        host, account_id, workspace_id, inner = init_runtime_native_unified()
        if host is not None:
            cfg.host = host
            cfg.account_id = account_id
            cfg.workspace_id = workspace_id
            logger.debug("[init_runtime_native_unified] runtime native auth configured")
            return inner
        logger.debug("[init_runtime_native_unified] no host detected")

    # Fall back to legacy providers (return host, inner).
    for init in [
        init_runtime_native_auth,
        init_runtime_repl_auth,
        init_runtime_legacy_auth,
    ]:
        if init is None:
            continue
        host, inner = init()
        if host is None:
            logger.debug(f"[{init.__name__}] no host detected")
            continue
        cfg.host = host
        logger.debug(f"[{init.__name__}] runtime native auth configured")
        return inner
    return None


@credentials_strategy("runtime", [], supports_group=False)
def runtime_native_auth(cfg: "Config") -> Optional[CredentialsProvider]:
    return _runtime_native_auth(cfg)


@oauth_credentials_strategy("runtime-oauth", ["scopes"], supports_group=True)
def runtime_oauth(cfg: "Config") -> Optional[CredentialsProvider]:
    if "DATABRICKS_RUNTIME_VERSION" not in os.environ:
        return None

    def get_notebook_pat_token() -> Optional[str]:
        native_auth = _runtime_native_auth(cfg)
        if native_auth is None:
            return None
        notebook_pat_token = None
        notebook_pat_authorization = native_auth().get("Authorization", "").strip()
        if notebook_pat_authorization.lower().startswith("bearer "):
            notebook_pat_token = notebook_pat_authorization[len("bearer ") :].strip()
        return notebook_pat_token

    notebook_pat_token = get_notebook_pat_token()
    if notebook_pat_token is None:
        return None

    token_source = oauth.PATOAuthTokenExchange(
        get_original_token=get_notebook_pat_token,
        host=cfg.host,
        scopes=cfg.get_scopes_as_string(),
        authorization_details=cfg.authorization_details,
        group_id=cfg.group_id,
        http_timeout_seconds=cfg.http_timeout_seconds,
    )

    def inner() -> Dict[str, str]:
        token = token_source.token()
        return {"Authorization": f"{token.token_type} {token.access_token}"}

    def token() -> oauth.Token:
        return token_source.token()

    return OAuthCredentialsProvider(inner, token)


def _client_secret_reader_for(cfg: "Config", attr_name: str) -> Optional[Callable[[], Optional[str]]]:
    # Duck-typed configs that predate secret reloading lack _secret_reader. They keep the fixed secret they were
    # built with instead of failing provider construction.
    secret_reader = getattr(cfg, "_secret_reader", None)
    return secret_reader(attr_name) if secret_reader is not None else None


@oauth_credentials_strategy("oauth-m2m", ["host", "client_id", "client_secret"], supports_group=True)
def oauth_service_principal(cfg: "Config") -> Optional[CredentialsProvider]:
    """Adds refreshed Databricks machine-to-machine OAuth Bearer token to every request,
    if /oidc/.well-known/oauth-authorization-server is available on the given host.
    """
    oidc = cfg.databricks_oidc_endpoints
    if oidc is None:
        return None

    endpoint_params = {"assume_group": cfg.group_id} if cfg.group_id else None
    token_source = oauth.ClientCredentials(
        client_id=cfg.client_id,
        client_secret=cfg.client_secret,
        token_url=oidc.token_endpoint,
        scopes=cfg.get_scopes_as_string(),
        use_header=True,
        disable_async=cfg.disable_async_token_refresh,
        authorization_details=cfg.authorization_details,
        endpoint_params=endpoint_params,
        http_timeout_seconds=cfg.http_timeout_seconds,
        _client_secret_reader=_client_secret_reader_for(cfg, "client_secret"),
    )

    def inner() -> Dict[str, str]:
        token = token_source.token()
        return {"Authorization": f"{token.token_type} {token.access_token}"}

    def token() -> oauth.Token:
        return token_source.token()

    return OAuthCredentialsProvider(inner, token)


@credentials_strategy("external-browser", ["host", "auth_type"], supports_group=True)
def external_browser(cfg: "Config") -> Optional[CredentialsProvider]:
    if cfg.auth_type != "external-browser":
        return None

    client_id, client_secret = None, None
    oidc_endpoints = None
    if cfg.client_id:
        client_id = cfg.client_id
        client_secret = cfg.client_secret
        oidc_endpoints = cfg.databricks_oidc_endpoints
    elif cfg.azure_client_id:
        # This branch authenticates against Azure Entra ID rather than Databricks OAuth,
        # so it cannot mint a group-scoped token.
        if cfg.group_id:
            raise _unsupported_group_role_assumption("external-browser with Azure Entra ID")
        client_id = cfg.azure_client_id
        client_secret = cfg.azure_client_secret
        oidc_endpoints = get_azure_entra_id_workspace_endpoints(cfg.host)
    if not client_id:
        client_id = "databricks-cli"
        oidc_endpoints = cfg.databricks_oidc_endpoints

    if not oidc_endpoints:
        return None

    scopes = cfg.get_scopes()
    if not cfg.disable_oauth_refresh_token:
        if "offline_access" not in scopes:
            scopes = scopes + ["offline_access"]

    # Load cached credentials from disk if they exist. Note that these are
    # local to the Python SDK and not reused by other SDKs.
    redirect_url = "http://localhost:8020"
    token_cache = oauth.TokenCache(
        host=cfg.host,
        oidc_endpoints=oidc_endpoints,
        client_id=client_id,
        client_secret=client_secret,
        redirect_url=redirect_url,
        scopes=scopes,
        profile=cfg.profile,
        group_id=cfg.group_id,
    )
    credentials = token_cache.load()
    if credentials:
        try:
            # Pro-actively refresh the loaded credentials. This is done
            # to detect if the token is expired and needs to be refreshed
            # by going through the OAuth login flow.
            credentials.token()
            return credentials(cfg)
        except requests.Timeout:
            # A new browser login could sign in as a different identity, so a timeout stops authentication.
            raise
        # TODO: We should ideally use more specific exceptions.
        except Exception as e:
            logger.warning(f"Failed to refresh cached token: {e}. Initiating new OAuth login flow")

    oauth_client = oauth.OAuthClient(
        oidc_endpoints=oidc_endpoints,
        client_id=client_id,
        redirect_url=redirect_url,
        client_secret=client_secret,
        scopes=scopes,
        group_id=cfg.group_id,
    )
    consent = oauth_client.initiate_consent()
    if not consent:
        return None

    credentials = consent.launch_external_browser()
    token_cache.save(credentials)
    return credentials(cfg)


def _ensure_host_present(cfg: "Config", token_source_for: Callable[[str], oauth.TokenSource]):
    """Resolves Azure Databricks workspace URL from ARM Resource ID"""
    if cfg.host:
        return
    if not cfg.azure_workspace_resource_id:
        return
    arm = cfg.arm_environment.resource_manager_endpoint
    token = token_source_for(arm).token()
    resp = requests.get(
        f"{arm}{cfg.azure_workspace_resource_id}?api-version=2018-04-01",
        headers={"Authorization": f"Bearer {token.access_token}"},
    )
    if not resp.ok:
        raise ValueError(f"Cannot resolve Azure Databricks workspace: {resp.content}")
    cfg.host = f"https://{resp.json()['properties']['workspaceUrl']}"


@oauth_credentials_strategy(
    "azure-client-secret",
    ["azure_client_id", "azure_client_secret"],
    supports_group=False,
)
def azure_service_principal(cfg: "Config") -> CredentialsProvider:
    """Adds refreshed Azure Active Directory (AAD) Service Principal OAuth tokens
    to every request, while automatically resolving different Azure environment endpoints.
    """

    def token_source_for(resource: str) -> oauth.TokenSource:
        aad_endpoint = cfg.arm_environment.active_directory_endpoint
        return oauth.ClientCredentials(
            client_id=cfg.azure_client_id,
            client_secret=cfg.azure_client_secret,
            token_url=f"{aad_endpoint}{cfg.azure_tenant_id}/oauth2/token",
            endpoint_params={"resource": resource},
            use_params=True,
            disable_async=cfg.disable_async_token_refresh,
            scopes=cfg.get_scopes_as_string(),
            authorization_details=cfg.authorization_details,
            http_timeout_seconds=cfg.http_timeout_seconds,
            _client_secret_reader=_client_secret_reader_for(cfg, "azure_client_secret"),
        )

    _ensure_host_present(cfg, token_source_for)
    cfg.load_azure_tenant_id()
    logger.info("Configured AAD token for Service Principal (%s)", cfg.azure_client_id)
    inner = token_source_for(cfg.effective_azure_login_app_id)
    cloud = token_source_for(cfg.arm_environment.service_management_endpoint)

    def refreshed_headers() -> Dict[str, str]:
        headers = {
            "Authorization": f"Bearer {inner.token().access_token}",
        }
        azure.add_workspace_id_header(cfg, headers)
        azure.add_sp_management_token(cloud, headers)
        return headers

    def token() -> oauth.Token:
        return inner.token()

    return OAuthCredentialsProvider(refreshed_headers, token)


@credentials_strategy("env-oidc", ["host"], supports_group=True)
def env_oidc(cfg) -> Optional[CredentialsProvider]:
    # Search for an OIDC ID token in DATABRICKS_OIDC_TOKEN environment variable
    # by default. This can be overridden by setting DATABRICKS_OIDC_TOKEN_ENV
    # to the name of an environment variable that contains the OIDC ID token.
    env_var = "DATABRICKS_OIDC_TOKEN"
    if cfg.oidc_token_env:
        env_var = cfg.oidc_token_env

    return oidc_credentials_provider(cfg, oidc.EnvIdTokenSource(env_var))


@credentials_strategy("file-oidc", ["host", "oidc_token_filepath"], supports_group=True)
def file_oidc(cfg) -> Optional[CredentialsProvider]:
    return oidc_credentials_provider(cfg, oidc.FileIdTokenSource(cfg.oidc_token_filepath))


def oidc_credentials_provider(cfg, id_token_source: oidc.IdTokenSource) -> Optional[CredentialsProvider]:
    """Creates a CredentialsProvider to sign requests with an OAuth token obtained
    by automatically performing the token exchange using the given IdTokenSource."""

    try:
        id_token_source.id_token()  # validate the id_token_source
    except Exception as e:
        logger.debug(f"Failed to get OIDC token: {e}")
        return None

    token_source = oidc.DatabricksOidcTokenSource(
        host=cfg.host,
        token_endpoint=cfg.databricks_oidc_endpoints.token_endpoint,
        client_id=cfg.client_id,
        account_id=cfg.account_id,
        id_token_source=id_token_source,
        disable_async=cfg.disable_async_token_refresh,
        scopes=cfg.get_scopes_as_string(),
        group_id=cfg.group_id,
        http_timeout_seconds=cfg.http_timeout_seconds,
    )

    def refreshed_headers() -> Dict[str, str]:
        token = token_source.token()
        return {"Authorization": f"{token.token_type} {token.access_token}"}

    def token() -> oauth.Token:
        return token_source.token()

    return OAuthCredentialsProvider(refreshed_headers, token)


def _oidc_credentials_provider(
    cfg: "Config", supplier_factory: Callable[[], Any], provider_name: str
) -> Optional[CredentialsProvider]:
    """
    Generic OIDC credentials provider that works with any OIDC token supplier.

    Args:
        cfg: Databricks configuration
        supplier_factory: Callable that returns an OIDC token supplier instance
        provider_name: Human-readable name (e.g., "GitHub OIDC", "Azure DevOps OIDC")

    Returns:
        OAuthCredentialsProvider if successful, None if supplier unavailable or token retrieval fails
    """
    # Try to create the supplier
    try:
        supplier = supplier_factory()
    except Exception as e:
        logger.debug(f"{provider_name}: {str(e)}")
        return None

    # Determine the audience for token exchange
    audience = cfg.token_audience
    if audience is None:
        audience = cfg.databricks_oidc_endpoints.token_endpoint

    # Try to get an OIDC token. If no supplier returns a token, we cannot use this authentication mode.
    id_token = supplier.get_oidc_token(audience)
    if not id_token:
        logger.debug(f"{provider_name}: no token available, skipping authentication method")
        return None

    logger.info(f"Configured {provider_name} authentication")

    def token_source_for(audience: str) -> oauth.TokenSource:
        id_token = supplier.get_oidc_token(audience)
        if not id_token:
            # Should not happen, since we checked it above.
            raise Exception(f"Cannot get {provider_name} token")

        endpoint_params = {
            "subject_token_type": "urn:ietf:params:oauth:token-type:jwt",
            "subject_token": id_token,
            "grant_type": "urn:ietf:params:oauth:grant-type:token-exchange",
        }
        if cfg.group_id:
            endpoint_params["assume_group"] = cfg.group_id

        return oauth.ClientCredentials(
            client_id=cfg.client_id,
            client_secret="",  # we have no (rotatable) secrets in OIDC flow
            token_url=cfg.databricks_oidc_endpoints.token_endpoint,
            endpoint_params=endpoint_params,
            scopes=cfg.get_scopes_as_string(),
            use_params=True,
            disable_async=cfg.disable_async_token_refresh,
            authorization_details=cfg.authorization_details,
            http_timeout_seconds=cfg.http_timeout_seconds,
        )

    def refreshed_headers() -> Dict[str, str]:
        token = token_source_for(audience).token()
        return {"Authorization": f"{token.token_type} {token.access_token}"}

    def token() -> oauth.Token:
        return token_source_for(audience).token()

    return OAuthCredentialsProvider(refreshed_headers, token)


@oauth_credentials_strategy("github-oidc", ["host", "client_id"], supports_group=True)
def github_oidc(cfg: "Config") -> Optional[CredentialsProvider]:
    """
    GitHub OIDC authentication uses a Token Supplier to get a JWT Token and exchanges
    it for a Databricks Token.

    Supported in GitHub Actions with OIDC service connections.
    """
    return _oidc_credentials_provider(
        cfg=cfg,
        supplier_factory=lambda: oidc_token_supplier.GitHubOIDCTokenSupplier(),
        provider_name="GitHub OIDC",
    )


@oauth_credentials_strategy("azure-devops-oidc", ["host", "client_id"], supports_group=True)
def azure_devops_oidc(cfg: "Config") -> Optional[CredentialsProvider]:
    """
    Azure DevOps OIDC authentication uses a Token Supplier to get a JWT Token
    and exchanges it for a Databricks Token.

    Supported in Azure DevOps pipelines with OIDC service connections.
    """
    return _oidc_credentials_provider(
        cfg=cfg,
        supplier_factory=lambda: oidc_token_supplier.AzureDevOpsOIDCTokenSupplier(),
        provider_name="Azure DevOps OIDC",
    )


# Azure Client ID is the minimal thing we need, as otherwise we get AADSTS700016: Application with
# identifier 'https://token.actions.githubusercontent.com' was not found in the directory '...'.
@oauth_credentials_strategy("github-oidc-azure", ["host", "azure_client_id"], supports_group=False)
def github_oidc_azure(cfg: "Config") -> Optional[CredentialsProvider]:
    if "ACTIONS_ID_TOKEN_REQUEST_TOKEN" not in os.environ:
        # not in GitHub actions
        return None

    token = oidc_token_supplier.GitHubOIDCTokenSupplier().get_oidc_token("api://AzureADTokenExchange")
    if not token:
        return None

    logger.info(
        "Configured AAD token for GitHub Actions OIDC (%s)",
        cfg.azure_client_id,
    )

    aad_endpoint = cfg.arm_environment.active_directory_endpoint
    if not cfg.azure_tenant_id:
        # detect Azure AD Tenant ID if it's not specified directly
        token_endpoint = get_azure_entra_id_workspace_endpoints(cfg.host).token_endpoint
        cfg.azure_tenant_id = token_endpoint.replace(aad_endpoint, "").split("/")[0]

    inner = oauth.ClientCredentials(
        client_id=cfg.azure_client_id,
        client_secret="",  # we have no (rotatable) secrets in OIDC flow
        token_url=f"{aad_endpoint}{cfg.azure_tenant_id}/oauth2/token",
        endpoint_params={
            "client_assertion_type": "urn:ietf:params:oauth:client-assertion-type:jwt-bearer",
            "resource": cfg.effective_azure_login_app_id,
            "client_assertion": token,
        },
        use_params=True,
        disable_async=cfg.disable_async_token_refresh,
        scopes=cfg.get_scopes_as_string(),
        authorization_details=cfg.authorization_details,
        http_timeout_seconds=cfg.http_timeout_seconds,
    )

    def refreshed_headers() -> Dict[str, str]:
        token = inner.token()
        return {"Authorization": f"{token.token_type} {token.access_token}"}

    def token() -> oauth.Token:
        return inner.token()

    return OAuthCredentialsProvider(refreshed_headers, token)


GcpScopes = [
    "https://www.googleapis.com/auth/cloud-platform",
    "https://www.googleapis.com/auth/compute",
]


@oauth_credentials_strategy("google-credentials", ["host", "google_credentials"], supports_group=False)
def google_credentials(cfg: "Config") -> Optional[CredentialsProvider]:
    # Reads credentials as JSON. Credentials can be either a path to JSON file, or actual JSON string.
    # Obtain the id token by providing the json file path and target audience.
    if os.path.isfile(cfg.google_credentials):
        with io.open(cfg.google_credentials, "r", encoding="utf-8") as json_file:
            account_info = json.load(json_file)
    else:
        # If the file doesn't exist, assume that the config is the actual JSON content.
        account_info = json.loads(cfg.google_credentials)

    credentials = service_account.IDTokenCredentials.from_service_account_info(
        info=account_info, target_audience=cfg.host
    )

    request = Request()

    gcp_credentials = service_account.Credentials.from_service_account_info(info=account_info, scopes=GcpScopes)

    def token() -> oauth.Token:
        credentials.refresh(request)
        return credentials.token

    def refreshed_headers() -> Dict[str, str]:
        credentials.refresh(request)
        headers = {"Authorization": f"Bearer {credentials.token}"}
        # GCP SA Access token is only required for specific account level operations.
        # It is possible that a user does not have persomissions to mint the GCP SA access token,
        # but this is not a blocking error at this point.
        try:
            gcp_credentials.refresh(request)
            headers["X-Databricks-GCP-SA-Access-Token"] = gcp_credentials.token
        except Exception as e:
            logger.warning(f"Failed to refresh GCP credentials: {e}")
        return headers

    return OAuthCredentialsProvider(refreshed_headers, token)


@oauth_credentials_strategy("google-id", ["host", "google_service_account"], supports_group=False)
def google_id(cfg: "Config") -> Optional[CredentialsProvider]:
    credentials, _project_id = google.auth.default()

    # Create the impersonated credential.
    target_credentials = impersonated_credentials.Credentials(
        source_credentials=credentials,
        target_principal=cfg.google_service_account,
        target_scopes=[],
    )

    # Set the impersonated credential, target audience and token options.
    id_creds = impersonated_credentials.IDTokenCredentials(
        target_credentials, target_audience=cfg.host, include_email=True
    )

    gcp_impersonated_credentials = impersonated_credentials.Credentials(
        source_credentials=credentials,
        target_principal=cfg.google_service_account,
        target_scopes=GcpScopes,
    )

    request = Request()

    def token() -> oauth.Token:
        id_creds.refresh(request)
        return id_creds.token

    def refreshed_headers() -> Dict[str, str]:
        id_creds.refresh(request)
        headers = {"Authorization": f"Bearer {id_creds.token}"}
        # GCP SA Access token is only required for specific account level operations.
        # It is possible that a user does not have persomissions to mint the GCP SA access token,
        # but this is not a blocking error at this point.
        try:
            gcp_impersonated_credentials.refresh(request)
            headers["X-Databricks-GCP-SA-Access-Token"] = gcp_impersonated_credentials.token
        except Exception as e:
            logger.warning(f"Failed to refresh GCP impersonated credentials: {e}")
        return headers

    return OAuthCredentialsProvider(refreshed_headers, token)


@dataclasses.dataclass(order=True)
class CliVersion:
    """Semver version triple of the Databricks CLI.

    Three sentinel states in the (major, minor, patch) tuple:
      * `(-1, -1, -1)` — the default, meaning version detection failed. It
        compares less than every real release so every feature gate fails.
      * `(0, 0, 0)` — the CLI's default dev build, emitted when the binary
        was built without version metadata. See `is_default_dev_build`.
      * anything else — a real CLI version.

    Prerelease tags (e.g. "-rc.1", "-dev+commit") are deliberately ignored:
    for our purposes the base triple is sufficient, and feature gates are
    release-based so a prerelease of a version with a flag is assumed to
    have the flag too.
    """

    major: int = -1
    minor: int = -1
    patch: int = -1

    @property
    def is_default_dev_build(self) -> bool:
        """True when the CLI reports (0, 0, 0), i.e. its default dev build.

        Narrowly matches the CLI's "no version injected" marker: its version
        metadata stays at the zero defaults. A version the user explicitly
        set (e.g. v1.0.0-dev) is intentional and is not flagged here.
        """
        return (self.major, self.minor, self.patch) == (0, 0, 0)

    def __str__(self) -> str:
        if self == CliVersion():
            return "unknown"
        if self.is_default_dev_build:
            return "v0.0.0-dev"
        return f"v{self.major}.{self.minor}.{self.patch}"


class CliTokenSource(oauth.Refreshable):
    def __init__(
        self,
        cmd: List[str],
        token_type_field: str,
        access_token_field: str,
        expiry_field: str,
        disable_async: bool = True,
    ):
        super().__init__(disable_async=disable_async)
        self._cmd = cmd
        self._token_type_field = token_type_field
        self._access_token_field = access_token_field
        self._expiry_field = expiry_field

    @staticmethod
    def _parse_expiry(expiry: str) -> datetime:
        expiry = expiry.rstrip("Z").split(".")[0]
        for fmt in ("%Y-%m-%d %H:%M:%S", "%Y-%m-%dT%H:%M:%S"):
            try:
                return datetime.strptime(expiry, fmt)
            except ValueError as e:
                last_e = e
        if last_e:
            raise last_e

    def _exec_cli_command(self, cmd: List[str]) -> oauth.Token:
        try:
            out = _run_subprocess(cmd, capture_output=True, check=True)
            it = json.loads(out.stdout.decode())
            expires_on = self._parse_expiry(it[self._expiry_field])
            return oauth.Token(
                access_token=it[self._access_token_field],
                token_type=it[self._token_type_field],
                expiry=expires_on,
            )
        except ValueError as e:
            raise ValueError(f"cannot unmarshal CLI result: {e}")
        except subprocess.CalledProcessError as e:
            stdout = e.stdout.decode().strip()
            stderr = e.stderr.decode().strip()
            message = "\n".join(filter(None, [stdout, stderr]))
            raise IOError(f"cannot get access token: {message}") from e

    def refresh(self) -> oauth.Token:
        return self._exec_cli_command(self._cmd)


# Characters that cmd.exe interprets when they appear outside double quotes.
_WINDOWS_SHELL_SPECIAL_CHARS = frozenset("()&|<>^")


def _quote_windows_shell_arg(arg: str) -> str:
    """Quotes a single argument for a command line that is run through cmd.exe.

    subprocess.list2cmdline only quotes arguments that contain whitespace, so an argument
    such as a path with a "(" is passed to cmd.exe unquoted and gets split. Such
    arguments are wrapped in double quotes, inside which cmd.exe treats them literally.
    """
    quoted = subprocess.list2cmdline([arg])
    if quoted.startswith('"') or not _WINDOWS_SHELL_SPECIAL_CHARS.intersection(arg):
        return quoted
    # Double trailing backslashes so that they do not escape the closing quote.
    trailing_backslashes = len(quoted) - len(quoted.rstrip("\\"))
    return '"' + quoted + "\\" * trailing_backslashes + '"'


def _run_subprocess(
    popenargs,
    input=None,
    capture_output=True,
    timeout=None,
    check=False,
    **kwargs,
) -> subprocess.CompletedProcess:
    """Runs subprocess with given arguments.
    This handles OS-specific modifications that need to be made to the invocation of subprocess.run.
    """
    kwargs["shell"] = sys.platform.startswith("win")
    # windows requires shell=True to be able to execute 'az login' or other commands
    # cannot use shell=True all the time, as it breaks macOS
    logging.debug(f"Running command: {' '.join(popenargs)}")
    if kwargs["shell"]:
        popenargs = " ".join(_quote_windows_shell_arg(arg) for arg in popenargs)
    return subprocess.run(
        popenargs,
        input=input,
        capture_output=capture_output,
        timeout=timeout,
        check=check,
        **kwargs,
    )


class AzureCliTokenSource(CliTokenSource):
    """Obtain the token granted by `az login` CLI command"""

    def __init__(
        self,
        resource: str,
        subscription: Optional[str] = None,
        tenant: Optional[str] = None,
    ):
        cmd = [
            "az",
            "account",
            "get-access-token",
            "--resource",
            resource,
            "--output",
            "json",
        ]
        if subscription is not None:
            cmd.append("--subscription")
            cmd.append(subscription)
        if tenant and not self.__is_cli_using_managed_identity():
            cmd.extend(["--tenant", tenant])
        super().__init__(
            cmd=cmd,
            token_type_field="tokenType",
            access_token_field="accessToken",
            expiry_field="expiresOn",
        )

    @staticmethod
    def __is_cli_using_managed_identity() -> bool:
        """Checks whether the current CLI session is authenticated using managed identity."""
        try:
            cmd = ["az", "account", "show", "--output", "json"]
            out = _run_subprocess(cmd, capture_output=True, check=True)
            account = json.loads(out.stdout.decode())
            user = account.get("user")
            if user is None:
                return False
            return user.get("type") == "servicePrincipal" and user.get("name") in [
                "systemAssignedIdentity",
                "userAssignedIdentity",
            ]
        except subprocess.CalledProcessError as e:
            logger.debug("Failed to get account information from Azure CLI", exc_info=e)
            return False

    def is_human_user(self) -> bool:
        """The UPN claim is the username of the user, but not the Service Principal.

        Azure CLI can be authenticated by both human users (`az login`) and service principals. In case of service
        principals, it can be either OIDC from GitHub or login with a password:

            ~ $ az login --service-principal --user $clientID --password $clientSecret --tenant $tenantID

        Human users get more claims:
        - 'amr' - how the subject of the token was authenticated
        - 'name', 'family_name', 'given_name' - human-readable values that identifies the subject of the token
        - 'scp' with `user_impersonation` value, that shows the set of scopes exposed by your application for which
              the client application has requested (and received) consent
        - 'unique_name' - a human-readable value that identifies the subject of the token. This value is not
              guaranteed to be unique within a tenant and should be used only for display purposes.
        - 'upn' - The username of the user.
        """
        return "upn" in self.token().jwt_claims()

    @staticmethod
    def for_resource(cfg: "Config", resource: str) -> "AzureCliTokenSource":
        subscription = AzureCliTokenSource.get_subscription(cfg)
        if subscription is not None:
            token_source = AzureCliTokenSource(resource, subscription=subscription, tenant=cfg.azure_tenant_id)
            try:
                # This will fail if the user has access to the workspace, but not to the subscription
                # itself.
                # In such case, we fall back to not using the subscription.
                token_source.token()
                return token_source
            except OSError:
                logger.warning("Failed to get token for subscription. Using resource only token.")

        token_source = AzureCliTokenSource(resource, subscription=None, tenant=cfg.azure_tenant_id)
        token_source.token()
        return token_source

    @staticmethod
    def get_subscription(cfg: "Config") -> Optional[str]:
        resource = cfg.azure_workspace_resource_id
        if resource is None or resource == "":
            return None
        components = resource.split("/")
        if len(components) < 3:
            logger.warning("Invalid azure workspace resource ID")
            return None
        return components[2]


@credentials_strategy("azure-cli", ["effective_azure_login_app_id"], supports_group=False)
def azure_cli(cfg: "Config") -> Optional[CredentialsProvider]:
    """Adds refreshed OAuth token granted by `az login` command to every request."""
    cfg.load_azure_tenant_id()
    token_source = None
    mgmt_token_source = None
    try:
        token_source = AzureCliTokenSource.for_resource(cfg, cfg.effective_azure_login_app_id)
    except FileNotFoundError:
        doc = "https://docs.microsoft.com/en-us/cli/azure/?view=azure-cli-latest"
        logger.debug(f"Most likely Azure CLI is not installed. See {doc} for details")
        return None
    except OSError as e:
        logger.debug("skipping Azure CLI auth", exc_info=e)
        logger.debug("This may happen if you are attempting to login to a dev or staging workspace")
        return None

    if not token_source.is_human_user():
        try:
            management_endpoint = cfg.arm_environment.service_management_endpoint
            mgmt_token_source = AzureCliTokenSource.for_resource(cfg, management_endpoint)
        except Exception as e:
            logger.debug(
                "Not including service management token in headers",
                exc_info=e,
            )
            mgmt_token_source = None

    _ensure_host_present(cfg, lambda resource: AzureCliTokenSource.for_resource(cfg, resource))
    logger.info("Using Azure CLI authentication with AAD tokens")

    def inner() -> Dict[str, str]:
        token = token_source.token()
        headers = {"Authorization": f"{token.token_type} {token.access_token}"}
        azure.add_workspace_id_header(cfg, headers)
        if mgmt_token_source:
            azure.add_sp_management_token(mgmt_token_source, headers)
        return headers

    return inner


class DatabricksCliTokenSource(CliTokenSource):
    """Obtain the token granted by `databricks auth login` CLI command"""

    def __init__(self, cfg: "Config"):
        cli_path = cfg.databricks_cli_path

        # If the path is not specified look for "databricks" / "databricks.exe" in PATH.
        if not cli_path:
            try:
                # Try to find "databricks" in PATH
                cli_path = self.__class__._find_executable("databricks")
            except FileNotFoundError as e:
                # If "databricks" is not found, try to find "databricks.exe" in PATH (Windows)
                if platform.system() == "Windows":
                    cli_path = self.__class__._find_executable("databricks.exe")
                else:
                    raise e

        # If the path is unqualified, look it up in PATH.
        elif cli_path.count("/") == 0:
            cli_path = self.__class__._find_executable(cli_path)

        cmd = self.__class__._resolve_cli_command(cli_path, cfg)

        # get_scopes() defaults to ["all-apis"] when nothing is configured, which would
        # cause false-positive mismatches against every token that wasn't issued with
        # exactly ["all-apis"]. Only validate when scopes are explicitly set (either
        # directly in code or loaded from a CLI profile).
        self._requested_scopes = cfg.get_scopes() if cfg.scopes else None
        self._host = cfg.host

        super().__init__(
            cmd=cmd,
            token_type_field="token_type",
            access_token_field="access_token",
            expiry_field="expiry",
            disable_async=cfg.disable_async_token_refresh,
        )

    def refresh(self) -> oauth.Token:
        # The scope validation lives in refresh() because this is the only method that
        # produces new tokens (see Refreshable._token assignments). By overriding here,
        # every token is validated — both at initial auth and on every subsequent refresh
        # when the cached token expires. This catches cases where a user re-authenticates
        # mid-session with different scopes.
        token = super().refresh()
        if self._requested_scopes:
            self._validate_token_scopes(token)
        return token

    # offline_access controls whether the IdP issues a refresh token. It does not
    # grant any API permissions, so its presence or absence should not cause a
    # scope mismatch error.
    _SCOPES_IGNORED_FOR_COMPARISON = {"offline_access"}

    def _validate_token_scopes(self, token: oauth.Token):
        """Validate that the token's scopes match the requested scopes from the config.

        The `databricks auth token` command does not accept scopes yet. It returns whatever
        token was cached from the last `databricks auth login`. If a user configures
        specific scopes in the SDK config but their cached CLI token was issued with
        different scopes, requests will silently use the wrong scopes. This check
        surfaces that mismatch early with an actionable error telling the user how to
        re-authenticate with the correct scopes.
        """
        claims = token.jwt_claims()
        if not claims:
            logger.debug("Could not decode token as JWT to validate scopes")
            return

        token_scopes_raw = claims.get("scope")
        if token_scopes_raw is None:
            logger.debug("Token does not contain 'scope' claim, skipping scope validation")
            return

        if isinstance(token_scopes_raw, str):
            token_scopes = set(token_scopes_raw.split())
        elif isinstance(token_scopes_raw, list):
            token_scopes = {str(s) for s in token_scopes_raw}
        else:
            logger.debug(f"Unexpected 'scope' claim type: {type(token_scopes_raw)}")
            return

        token_scopes -= self._SCOPES_IGNORED_FOR_COMPARISON
        requested_scopes = set(self._requested_scopes) - self._SCOPES_IGNORED_FOR_COMPARISON

        if token_scopes != requested_scopes:
            raise ValueError(
                f"Token issued by Databricks CLI has scopes {sorted(token_scopes)} which do not match "
                f"the configured scopes {sorted(requested_scopes)}. Please re-authenticate "
                f"with the desired scopes by running `databricks auth login` with the --scopes flag."
                f"Scopes default to all-apis."
            )

    # --profile support added in CLI v0.207.1: https://github.com/databricks/cli/pull/855
    _CLI_VERSION_FOR_PROFILE = CliVersion(0, 207, 1)

    # --force-refresh support added in CLI v0.296.0: https://github.com/databricks/cli/pull/4767
    _CLI_VERSION_FOR_FORCE_REFRESH = CliVersion(0, 296, 0)

    @staticmethod
    def _parse_cli_version(output: str) -> CliVersion:
        """Parse the JSON output of `databricks version --output json`.

        Takes Major/Minor/Patch from the JSON's pre-parsed numeric fields. The
        `Prerelease` JSON field and the `Version` string are intentionally
        ignored: for our feature-gate purposes the base triple is sufficient,
        and the (0, 0, 0) case already identifies the default dev build (a
        CLI built without version metadata leaves these fields at their zero
        defaults).

        Returns CliVersion() (unknown, (-1, -1, -1)) on failure so that an
        unparseable version disables every feature gate.
        """
        try:
            data = json.loads(output)
            return CliVersion(
                int(data["Major"]),
                int(data["Minor"]),
                int(data["Patch"]),
            )
        except (json.JSONDecodeError, KeyError, TypeError, ValueError) as e:
            logger.debug(f"Failed to parse Databricks CLI version from output: {output!r} ({e})")
            return CliVersion()

    @staticmethod
    @functools.lru_cache(maxsize=8)
    def _probe_cli_version(cli_path: str) -> "CliVersion":
        """Run `databricks version --output json` and return the parsed CliVersion.

        Cached by `cli_path` for the Python process lifetime: a successful probe
        against an immutable binary doesn't need to be repeated. Subprocess-level
        failures (timeout, OSError, CalledProcessError) raise out instead of
        returning a sentinel, so transient errors are NOT cached and the next
        caller retries — see `_get_cli_version` for the catching wrapper.

        The 5-second timeout prevents a hung CLI (first-run disk scan, antivirus,
        stdin wait) from wedging SDK init indefinitely.
        """
        out = _run_subprocess(
            [cli_path, "version", "--output", "json"],
            capture_output=True,
            check=True,
            timeout=5,
        )
        return DatabricksCliTokenSource._parse_cli_version(out.stdout.decode())

    @staticmethod
    def _get_cli_version(cli_path: str) -> "CliVersion":
        """Probe wrapper that catches subprocess failures and returns CliVersion().

        The catch is intentionally outside the cached helper so a transient failure
        (timeout, AV scan, sandbox quota, etc.) does not pin every subsequent
        DatabricksCliTokenSource to the conservative fallback for the rest of the
        process lifetime.
        """
        try:
            return DatabricksCliTokenSource._probe_cli_version(cli_path)
        except Exception as e:
            logger.warning(f"Failed to detect Databricks CLI version: {e}. Falling back to conservative flag set.")
            return CliVersion()

    @staticmethod
    def _resolve_cli_command(cli_path: str, cfg: "Config") -> List[str]:
        """Detect CLI version and build the auth-token command.

        Raises IOError with a precise message when no usable command can be
        built (missing profile/host, or --profile-unsupported CLI with no host
        fallback configured). IOError matches the exception type already
        handled by the `databricks_cli()` credential-chain strategy, so
        graceful-skip behaviour is preserved.
        """
        version = DatabricksCliTokenSource._get_cli_version(cli_path)
        if version.is_default_dev_build:
            # A default-marker dev build has no injected version, so every
            # feature gate fails via at_least. Surface an informational hint so
            # users know why their feature flags aren't taking effect.
            logger.info(
                f"Databricks CLI {version} is a development build; feature detection will use "
                "conservative fallbacks. Rebuild the CLI with an explicit version to enable "
                "capability-based flag selection."
            )
        try:
            return DatabricksCliTokenSource._build_cli_command(cli_path, cfg, version)
        except IOError as e:
            raise IOError(f"cannot configure CLI token source: {e}") from e

    @staticmethod
    def _build_cli_command(cli_path: str, cfg: "Config", version: CliVersion) -> List[str]:
        """Build the full CLI command, including capability-gated flags.

        Delegates the profile/host decision to _build_core_cli_command and
        appends --force-refresh when supported.
        """
        cmd = DatabricksCliTokenSource._build_core_cli_command(cli_path, cfg, version)
        if version >= DatabricksCliTokenSource._CLI_VERSION_FOR_FORCE_REFRESH:
            cmd.append("--force-refresh")
        elif version == CliVersion() or version.is_default_dev_build:
            # Detection failed or no version metadata — we can't prove the CLI
            # lacks --force-refresh, just failed to confirm it. Upstream has
            # already logged the underlying cause, so use softer wording.
            logger.warning(
                f"Could not confirm --force-refresh support for Databricks CLI {version} "
                f"(requires >= {DatabricksCliTokenSource._CLI_VERSION_FOR_FORCE_REFRESH}). "
                "The CLI's token cache may provide stale tokens."
            )
        else:
            logger.warning(
                f"Databricks CLI {version} does not support --force-refresh "
                f"(requires >= {DatabricksCliTokenSource._CLI_VERSION_FOR_FORCE_REFRESH}). "
                "The CLI's token cache may provide stale tokens."
            )
        return cmd

    @staticmethod
    def _build_core_cli_command(cli_path: str, cfg: "Config", version: CliVersion) -> List[str]:
        """Build the base `auth token` command without capability-gated flags.

        Falls back to --host when --profile is either not configured or not
        supported by the installed CLI. Raises IOError describing which
        piece of configuration is missing when no command can be built.
        """
        if not cfg.profile:
            try:
                return DatabricksCliTokenSource._build_host_command(cli_path, cfg)
            except IOError as e:
                raise IOError(f"neither profile nor host is configured: {e}") from e

        # Flag --profile is a global flag and is recognized for all
        # commands even the ones that do not support it. Only use --profile
        # in CLI versions that are known to support it in `auth token`.
        if version < DatabricksCliTokenSource._CLI_VERSION_FOR_PROFILE:
            # For the unknown (detection failed) and dev-build (no version
            # metadata) cases we can't actually prove the CLI lacks --profile;
            # we just failed to confirm it. Log accordingly.
            if version == CliVersion() or version.is_default_dev_build:
                logger.warning(
                    f"Could not confirm --profile support for Databricks CLI {version} "
                    f"(requires >= {DatabricksCliTokenSource._CLI_VERSION_FOR_PROFILE}). "
                    "Falling back to --host."
                )
            else:
                logger.warning(
                    f"Databricks CLI {version} does not support --profile "
                    f"(requires >= {DatabricksCliTokenSource._CLI_VERSION_FOR_PROFILE}). "
                    "Falling back to --host."
                )
            try:
                return DatabricksCliTokenSource._build_host_command(cli_path, cfg)
            except IOError as e:
                raise IOError(
                    f"Databricks CLI {version} does not support --profile "
                    f"(requires >= {DatabricksCliTokenSource._CLI_VERSION_FOR_PROFILE}) "
                    f"and no host fallback is configured: {e}"
                ) from e

        return [cli_path, "auth", "token", "--profile", cfg.profile]

    @staticmethod
    def _build_host_command(cli_path: str, cfg: "Config") -> List[str]:
        """Build the --host based auth token command. Raises when cfg.host is unset."""
        if not cfg.host:
            raise IOError("host is not set")
        cmd = [cli_path, "auth", "token", "--host", cfg.host]
        # Older Databricks CLIs need --account-id for account-scoped calls;
        # unified hosts don't use this path.
        if cfg.client_type == ClientType.ACCOUNT:
            cmd += ["--account-id", cfg.account_id]
        return cmd

    # Files at least this large are assumed to be the Go CLI without reading them.
    _CLI_MIN_SIZE = 1024 * 1024

    # Identifies the legacy CLI's pip entry point script. The imported name is omitted
    # because it changed from `cli` to `main` in 0.17.8.
    _LEGACY_CLI_MARKER = b"from databricks_cli.cli import "

    @staticmethod
    def _find_executable(name) -> str:
        err = FileNotFoundError("Most likely the Databricks CLI is not installed")
        for dir in os.getenv("PATH", default="").split(os.path.pathsep):
            path = pathlib.Path(dir).joinpath(name).resolve()
            if not path.is_file():
                continue

            if path.stat().st_size < DatabricksCliTokenSource._CLI_MIN_SIZE:
                try:
                    content = path.read_bytes()
                except OSError:
                    continue
                if DatabricksCliTokenSource._LEGACY_CLI_MARKER in content:
                    err = FileNotFoundError("Databricks CLI version <0.100.0 detected")
                    continue

            return str(path)

        raise err


@oauth_credentials_strategy("databricks-cli", ["host"], supports_group=False)
def databricks_cli(cfg: "Config") -> Optional[CredentialsProvider]:
    try:
        token_source = DatabricksCliTokenSource(cfg)
    except FileNotFoundError as e:
        logger.debug(e)
        return None

    try:
        token_source.token()
    except IOError as e:
        if "databricks OAuth is not" in str(e):
            logger.debug(f"OAuth not configured or not available: {e}")
            return None
        raise e
    except ValueError as e:
        # Scope validation failed. When the user explicitly selected databricks-cli auth,
        # surface the mismatch immediately so they get an actionable error. When we're being
        # tried as part of the default credential chain, step aside so other providers get
        # a chance (DefaultCredentials filters by auth_type before calling us, so this
        # condition is only true when the user explicitly set auth_type="databricks-cli").
        if cfg.auth_type == "databricks-cli":
            raise
        logger.warning(f"Databricks CLI token scope mismatch, skipping: {e}")
        return None

    logger.info("Using Databricks CLI authentication")

    def inner() -> Dict[str, str]:
        token = token_source.token()
        return {"Authorization": f"{token.token_type} {token.access_token}"}

    def token() -> oauth.Token:
        return token_source.token()

    return OAuthCredentialsProvider(inner, token)


class MetadataServiceTokenSource(oauth.Refreshable):
    """Obtain the token granted by Databricks Metadata Service"""

    METADATA_SERVICE_VERSION = "1"
    METADATA_SERVICE_VERSION_HEADER = "X-Databricks-Metadata-Version"
    METADATA_SERVICE_HOST_HEADER = "X-Databricks-Host"
    _metadata_service_timeout = 10  # seconds

    def __init__(self, cfg: "Config"):
        super().__init__()
        self.url = cfg.metadata_service_url
        self.host = cfg.host

    def refresh(self) -> oauth.Token:
        resp = requests.get(
            self.url,
            timeout=self._metadata_service_timeout,
            headers={
                self.METADATA_SERVICE_VERSION_HEADER: self.METADATA_SERVICE_VERSION,
                self.METADATA_SERVICE_HOST_HEADER: self.host,
            },
            proxies={
                # Explicitly exclude localhost from being proxied. This is necessary
                # for Metadata URLs which typically point to localhost.
                "no_proxy": "localhost,127.0.0.1"
            },
        )
        json_resp: dict[str, Union[str, float]] = resp.json()
        access_token = json_resp.get("access_token", None)
        if access_token is None:
            raise ValueError("Metadata Service returned empty token")
        token_type = json_resp.get("token_type", None)
        if token_type is None:
            raise ValueError("Metadata Service returned empty token type")
        if json_resp["expires_on"] in ["", None]:
            raise ValueError("Metadata Service returned invalid expiry")
        try:
            expiry = datetime.fromtimestamp(json_resp["expires_on"])
        except Exception:
            raise ValueError("Metadata Service returned invalid expiry")

        return oauth.Token(access_token=access_token, token_type=token_type, expiry=expiry)


@credentials_strategy("metadata-service", ["host", "metadata_service_url"], supports_group=False)
def metadata_service(cfg: "Config") -> Optional[CredentialsProvider]:
    """Adds refreshed token granted by Databricks Metadata Service to every request."""

    token_source = MetadataServiceTokenSource(cfg)
    token_source.token()
    logger.info("Using Databricks Metadata Service authentication")

    def inner() -> Dict[str, str]:
        token = token_source.token()
        return {"Authorization": f"{token.token_type} {token.access_token}"}

    return inner


# This Code is derived from Mlflow DatabricksModelServingConfigProvider
# https://github.com/mlflow/mlflow/blob/1219e3ef1aac7d337a618a352cd859b336cf5c81/mlflow/legacy_databricks_cli/configure/provider.py#L332
class ModelServingAuthProvider:
    USER_CREDENTIALS = "user_credentials"

    # Legacy classic model-serving mount. On the Serverless Platform the token instead lives under
    # SERVING_CREDENTIALS_DIR (there is no /var/credentials-secret mount) -- see
    # _model_dependency_oauth_token_path.
    _MODEL_DEPENDENCY_OAUTH_TOKEN_FILE_PATH = "/var/credentials-secret/model-dependencies-oauth-token"
    _MODEL_DEPENDENCY_OAUTH_TOKEN_FILE_NAME = "model-dependencies-oauth-token"

    @staticmethod
    def _model_dependency_oauth_token_path() -> str:
        # Prefer the Serverless Platform dynamic-secrets dir when it is set (non-empty); fall back to
        # the legacy classic mount so non-SP model serving is unchanged.
        serving_dir = os.environ.get("SERVING_CREDENTIALS_DIR", "").strip()
        if serving_dir:
            return os.path.join(serving_dir, ModelServingAuthProvider._MODEL_DEPENDENCY_OAUTH_TOKEN_FILE_NAME)
        return ModelServingAuthProvider._MODEL_DEPENDENCY_OAUTH_TOKEN_FILE_PATH

    def __init__(self, credential_type: Optional[str]):
        self.expiry_time = -1
        self.current_token = None
        self.refresh_duration = 300  # 300 Seconds
        self.credential_type = credential_type

    def should_fetch_model_serving_environment_oauth() -> bool:
        """
        Check whether this is the model serving environment
        Additionally check if the oauth token file path exists
        """

        is_in_model_serving_env = (
            os.environ.get("IS_IN_DB_MODEL_SERVING_ENV")
            or os.environ.get("IS_IN_DATABRICKS_MODEL_SERVING_ENV")
            or "false"
        )
        return is_in_model_serving_env == "true" and os.path.isfile(
            ModelServingAuthProvider._model_dependency_oauth_token_path()
        )

    def _get_model_dependency_oauth_token(self, should_retry=True) -> str:
        # Use Cached value if it is valid
        if self.current_token is not None and self.expiry_time > time.time():
            return self.current_token

        try:
            with open(ModelServingAuthProvider._model_dependency_oauth_token_path()) as f:
                oauth_dict = json.load(f)
                self.current_token = oauth_dict["OAUTH_TOKEN"][0]["oauthTokenValue"]
                self.expiry_time = time.time() + self.refresh_duration
        except Exception as e:
            # sleep and retry in case of any race conditions with OAuth refreshing
            if should_retry:
                logger.warning(
                    "Unable to read oauth token on first attmept in Model Serving Environment",
                    exc_info=e,
                )
                time.sleep(0.5)
                return self._get_model_dependency_oauth_token(should_retry=False)
            else:
                raise RuntimeError(
                    "Unable to read OAuth credentials from the file mounted in Databricks Model Serving"
                ) from e
        return self.current_token

    def _get_invokers_token(self):
        main_thread = threading.main_thread()
        thread_data = main_thread.__dict__
        invokers_token = None
        if "invokers_token" in thread_data:
            invokers_token = thread_data["invokers_token"]

        if invokers_token is None:
            raise RuntimeError("Unable to read Invokers Token in Databricks Model Serving")

        return invokers_token

    def get_databricks_host_token(self) -> Optional[Tuple[str, str]]:
        if not ModelServingAuthProvider.should_fetch_model_serving_environment_oauth():
            return None

        # read from DB_MODEL_SERVING_HOST_ENV_VAR if available otherwise MODEL_SERVING_HOST_ENV_VAR
        host = os.environ.get("DATABRICKS_MODEL_SERVING_HOST_URL") or os.environ.get("DB_MODEL_SERVING_HOST_URL")

        if self.credential_type == ModelServingAuthProvider.USER_CREDENTIALS:
            return (host, self._get_invokers_token())
        else:
            return (host, self._get_model_dependency_oauth_token())


def model_serving_auth_visitor(cfg: "Config", credential_type: Optional[str] = None) -> Optional[CredentialsProvider]:
    try:
        model_serving_auth_provider = ModelServingAuthProvider(credential_type)
        host, token = model_serving_auth_provider.get_databricks_host_token()
        if token is None:
            raise ValueError(
                "Got malformed auth (empty token) when fetching auth implicitly available in Model Serving Environment. Please contact Databricks support"
            )
        if cfg.host is None:
            cfg.host = host
    except Exception as e:
        logger.warning(
            "Unable to get auth from Databricks Model Serving Environment",
            exc_info=e,
        )
        return None
    logger.info("Using Databricks Model Serving Authentication")

    def inner() -> Dict[str, str]:
        # Call here again to get the refreshed token
        _, token = model_serving_auth_provider.get_databricks_host_token()
        return {"Authorization": f"Bearer {token}"}

    return inner


@credentials_strategy("model-serving", [], supports_group=False)
def model_serving_auth(cfg: "Config") -> Optional[CredentialsProvider]:
    if not ModelServingAuthProvider.should_fetch_model_serving_environment_oauth():
        logger.debug("model-serving: Not in Databricks Model Serving, skipping")
        return None

    return model_serving_auth_visitor(cfg)


class DefaultCredentials:
    """Select the first applicable credential provider from the chain"""

    def __init__(self) -> None:
        self._auth_type = "default"
        self._auth_providers = [
            pat_auth,
            basic_auth,
            metadata_service,
            oauth_service_principal,
            env_oidc,
            file_oidc,
            github_oidc,
            azure_service_principal,
            github_oidc_azure,
            azure_cli,
            azure_devops_oidc,
            external_browser,
            databricks_cli,
            runtime_oauth,
            runtime_native_auth,
            google_credentials,
            google_id,
            model_serving_auth,
        ]

    def auth_type(self) -> str:
        return self._auth_type

    def oauth_token(self, cfg: "Config") -> oauth.Token:
        for provider in self._auth_providers:
            auth_type = provider.auth_type()
            if auth_type != self._auth_type:
                # ignore other auth types if they don't match the selected one
                continue
            return provider.oauth_token(cfg)

    def __call__(self, cfg: "Config") -> CredentialsProvider:
        for provider in self._auth_providers:
            auth_type = provider.auth_type()
            if cfg.auth_type and auth_type != cfg.auth_type:
                # ignore other auth types if one is explicitly enforced
                logger.debug(f"Ignoring {auth_type} auth, because {cfg.auth_type} is preferred")
                continue
            logger.debug(f"Attempting to configure auth: {auth_type}")
            try:
                # The header factory might be None if the provider cannot be
                # configured for the current environment. For example, if the
                # provider requires some missing environment variables.
                header_factory = provider(cfg)
                if not header_factory:
                    continue

                self._auth_type = auth_type
                return header_factory
            except Exception as e:
                raise ValueError(f"{auth_type}: {e}") from e
        auth_flow_url = "https://docs.databricks.com/en/dev-tools/auth.html#databricks-client-unified-authentication"
        raise ValueError(
            f"cannot configure default credentials, please check {auth_flow_url} to configure credentials for your preferred authentication method."
        )


class ModelServingUserCredentials(CredentialsStrategy):
    """
    This credential strategy is designed for authenticating the Databricks SDK in the model serving environment using user-specific rights.
    In the model serving environment, the strategy retrieves a downscoped user token from the thread-local variable.
    In any other environments, the class defaults to the DefaultCredentialStrategy.
    To use this credential strategy, instantiate the WorkspaceClient with the ModelServingUserCredentials strategy as follows:

    invokers_client = WorkspaceClient(credential_strategy = ModelServingUserCredentials())
    """

    def __init__(self):
        self.credential_type = ModelServingAuthProvider.USER_CREDENTIALS
        self.default_credentials = DefaultCredentials()

    def auth_type(self):
        if ModelServingAuthProvider.should_fetch_model_serving_environment_oauth():
            return "model_serving_" + self.credential_type
        else:
            return self.default_credentials.auth_type()

    def __call__(self, cfg: "Config") -> CredentialsProvider:
        if ModelServingAuthProvider.should_fetch_model_serving_environment_oauth():
            if cfg.group_id:
                raise _unsupported_group_role_assumption("model-serving")
            header_factory = model_serving_auth_visitor(cfg, self.credential_type)
            if not header_factory:
                raise ValueError(
                    f"Unable to authenticate using {self.credential_type} in Databricks Model Serving Environment"
                )
            return header_factory
        else:
            return self.default_credentials(cfg)
