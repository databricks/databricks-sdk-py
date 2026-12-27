import copy
import logging
import os
import platform
import re
from dataclasses import dataclass
from typing import List, Optional, Tuple

from .version import __version__

try:
    import ssl
except ImportError:  # Python built without the _ssl module.
    ssl = None

# Constants
RUNTIME_KEY = "runtime"
CICD_KEY = "cicd"
AUTH_KEY = "auth"
META_HARNESS_KEY = "meta-harness"

_product_name = "unknown"
_product_version = "0.0.0"

logger = logging.getLogger("databricks.sdk.useragent")

_extra = []

# Precompiled regex patterns
alphanum_pattern = re.compile(r"^[a-zA-Z0-9_.+-]+$")

# Matches any single character not allowed in a User-Agent token. Used to
# sanitize free-form values (e.g. the AGENT/AI_AGENT fallback) by replacing
# disallowed characters with a hyphen.
alphanum_inverse_pattern = re.compile(r"[^a-zA-Z0-9_.+-]")

# official https://semver.org/ recommendation: https://regex101.com/r/Ly7O1x/
# with addition of "x" wildcards for minor/patch versions. Also, patch version may be omitted.
semver_pattern = re.compile(
    r"^"
    r"(?P<major>0|[1-9]\d*)\.(?P<minor>x|0|[1-9]\d*)(\.(?P<patch>x|0|[1-9x]\d*))?"
    r"(?:-(?P<pre_release>(?:0|[1-9]\d*|\d*[a-zA-Z-][0-9a-zA-Z-]*)"
    r"(?:\.(?:0|[1-9]\d*|\d*[a-zA-Z-][0-9a-zA-Z-]*))*))?"
    r"(?:\+(?P<build>[0-9a-zA-Z-]+(?:\.[0-9a-zA-Z-]+)*))?$"
)


def _match_alphanum(value):
    if not alphanum_pattern.fullmatch(value):
        raise ValueError(f"Invalid alphanumeric value: {value}")


def _match_semver(value):
    if not semver_pattern.fullmatch(value):
        raise ValueError(f"Invalid semantic version: {value}")


def _match_alphanum_or_semver(value):
    if not alphanum_pattern.fullmatch(value) and not semver_pattern.fullmatch(value):
        raise ValueError(f"Invalid value: {value}")


def product() -> Tuple[str, str]:
    """Return the global product name and version that will be submitted to Databricks on every request."""
    return _product_name, _product_version


def with_product(name: str, version: str):
    """Change the product name and version that will be submitted to Databricks on every request."""
    global _product_name, _product_version
    _match_alphanum(name)
    _match_semver(version)
    logger.debug(f"Changing product from {_product_name}/{_product_version} to {name}/{version}")
    _product_name = name
    _product_version = version


def _reset_product():
    """[Internal API] Reset product name and version to the default values.

    Used for testing purposes only."""
    global _product_name, _product_version
    _product_name = "unknown"
    _product_version = "0.0.0"


def with_extra(key: str, value: str):
    """Add extra metadata to all requests submitted to Databricks.

    User-specified extra metadata can be inserted into request headers to provide additional context to Databricks
    about usage of different tools in the Databricks ecosystem. This can be useful for collecting telemetry about SDK
    usage from tools that are built on top of the SDK.
    """
    global _extra
    _match_alphanum(key)
    _match_alphanum_or_semver(value)
    if (key, value) in _extra:
        return
    logger.debug(f"Adding {key}/{value} to User-Agent")
    _extra.append((key, value))


def extra() -> List[Tuple[str, str]]:
    """Returns the current extra metadata that will be submitted to Databricks on every request."""
    return copy.deepcopy(_extra)


def _reset_extra(extra: List[Tuple[str, str]]):
    """[INTERNAL API] Reset the extra metadata to a new list.

    Prefer using with_user_agent_extra instead of this method to avoid overwriting other information included in the
    user agent."""
    global _extra
    _extra = extra


def with_partner(partner: str):
    """Adds the given partner to the metadata submitted to Databricks on every request."""
    with_extra("partner", partner)


def _get_upstream_user_agent_info() -> List[Tuple[str, str]]:
    """[INTERNAL API] Return the upstream product and version if specified in the system environment."""
    product = os.getenv("DATABRICKS_SDK_UPSTREAM")
    version = os.getenv("DATABRICKS_SDK_UPSTREAM_VERSION")
    if not product or not version:
        return []
    return [("upstream", product), ("upstream-version", version)]


def _get_runtime_info() -> List[Tuple[str, str]]:
    """[INTERNAL API] Return the runtime version if running on Databricks."""
    if "DATABRICKS_RUNTIME_VERSION" in os.environ:
        runtime_version = os.environ["DATABRICKS_RUNTIME_VERSION"]
        if runtime_version != "":
            runtime_version = _sanitize_header_value(runtime_version)
            return [("runtime", runtime_version)]
    return []


def _sanitize_header_value(value: str) -> str:
    value = value.replace(" ", "-")
    value = value.replace("/", "-")
    return value


def _sanitize_agent_value(value: str) -> str:
    """Replace any character not allowed in a User-Agent token with a hyphen."""
    return alphanum_inverse_pattern.sub("-", value)


def _parse_tls_library(openssl_version: str) -> Optional[Tuple[str, str]]:
    """Return ("openssl", "3.0.13") for "OpenSSL 3.0.13 30 Jan 2024".

    Returns None unless the first two words are valid User-Agent tokens and the second word starts with a digit."""
    parts = openssl_version.split()
    if len(parts) < 2 or not parts[1][0].isdigit():
        return None
    name, version = parts[0].lower(), parts[1]
    if not alphanum_pattern.fullmatch(name) or not alphanum_pattern.fullmatch(version):
        return None
    return name, version


def to_string(
    alternate_product_info: Optional[Tuple[str, str]] = None,
    other_info: Optional[List[Tuple[str, str]]] = None,
) -> str:
    """Compute the full User-Agent header.

    The User-Agent header contains the product name, version, and other metadata that is submitted to Databricks on
    every request. There are some static components that are included by default in every request, like the SDK version,
    OS name, Python version, and TLS library. Other components can be optionally overridden or augmented in
    DatabricksConfig, like the product name, product version, and extra user-defined information."""
    base = []
    if alternate_product_info:
        base.append(alternate_product_info)
    else:
        base.append((_product_name, _product_version))
    base.extend(
        [
            ("databricks-sdk-py", __version__),
            ("python", platform.python_version()),
            ("os", platform.uname().system.lower()),
        ]
    )
    # getattr keeps a missing ssl module, or a replacement without OPENSSL_VERSION, from breaking every client.
    tls_library = _parse_tls_library(getattr(ssl, "OPENSSL_VERSION", ""))
    if tls_library:
        base.append(tls_library)
    if other_info:
        base.extend(other_info)
    base.extend(_extra)
    base.extend(_get_upstream_user_agent_info())
    base.extend(_get_runtime_info())
    if cicd_provider() != "":
        base.append((CICD_KEY, cicd_provider()))
    agent = agent_provider()
    if agent:
        base.append(("agent", agent))
    meta_harness = meta_harness_provider()
    if meta_harness:
        base.append((META_HARNESS_KEY, meta_harness))
    return " ".join(f"{k}/{v}" for k, v in base)


# List of CI/CD providers and pairs of envvar/value that are used to detect them.
_PROVIDERS = {
    "github": [("GITHUB_ACTIONS", "true")],
    "gitlab": [("GITLAB_CI", "true")],
    "jenkins": [("JENKINS_URL", "")],
    "azure-devops": [("TF_BUILD", "True")],
    "circle": [("CIRCLECI", "true")],
    "travis": [("TRAVIS", "true")],
    "bitbucket": [("BITBUCKET_BUILD_NUMBER", "")],
    "google-cloud-build": [
        ("PROJECT_ID", ""),
        ("BUILD_ID", ""),
        ("PROJECT_NUMBER", ""),
        ("LOCATION", ""),
    ],
    "aws-code-build": [("CODEBUILD_BUILD_ARN", "")],
    "tf-cloud": [("TFC_RUN_ID", "")],
}

# Private variable to store the CI/CD provider. This value is computed at
# the first invocation of cicd_providers() and is cached for subsequent calls.
_cicd_provider = None


def cicd_provider() -> str:
    """Return the CI/CD provider if detected, or an empty string otherwise."""

    # This function is safe because (i) assignation are atomic, and (ii)
    # computating the CI/CD provider is idempotent.
    global _cicd_provider
    if _cicd_provider is not None:
        return _cicd_provider

    providers = []
    for p in _PROVIDERS:
        found = True
        for envvar, value in _PROVIDERS[p]:
            v = os.getenv(envvar)
            if v is None or (value != "" and v != value):
                found = False
                break

        if found:
            providers.append(p)

    if len(providers) == 0:
        _cicd_provider = ""
    else:
        # TODO: reconsider what to do if multiple providers are detected.
        # The current mechanism as the benefit of being deterministic and
        # robust to ordering changes in _PROVIDERS.
        providers.sort()
        _cicd_provider = providers[0]

    return _cicd_provider


# Canonical list of known AI coding agents. Alphabetical by product name.
# Keep this list, and the AGENT / AI_AGENT fallback handling in
# _agent_env_fallback, in sync with databricks-sdk-go and databricks-sdk-java.
#
# Each record has a single env var that identifies the product by presence
# (the env var just needs to be set, even to an empty string).
@dataclass(frozen=True)
class _AgentRecord:
    env_var: str
    product: str


# Caps fallback values to keep the User-Agent bounded. Explicit-matcher
# products are short by construction; only the fallback path can carry
# arbitrary lengths.
_MAX_AGENT_FALLBACK_LEN = 64


_KNOWN_AGENTS: List[_AgentRecord] = [
    _AgentRecord("AMP_CURRENT_THREAD_ID", "amp"),  # https://ampcode.com/ (also sets AGENT=amp, handled centrally)
    _AgentRecord("ANTIGRAVITY_AGENT", "antigravity"),  # Closed source (Google)
    _AgentRecord("AUGMENT_AGENT", "augment"),  # https://www.augmentcode.com/
    _AgentRecord("CLAUDECODE", "claude-code"),  # https://github.com/anthropics/claude-code
    _AgentRecord("CLINE_ACTIVE", "cline"),  # https://github.com/cline/cline (v3.24.0+)
    _AgentRecord("CODEX_CI", "codex"),  # https://github.com/openai/codex
    _AgentRecord("COPILOT_CLI", "copilot-cli"),  # https://github.com/features/copilot
    _AgentRecord("CURSOR_AGENT", "cursor"),  # Closed source
    _AgentRecord("GEMINI_CLI", "gemini-cli"),  # https://google-gemini.github.io/gemini-cli
    _AgentRecord(
        "GOOSE_TERMINAL", "goose"
    ),  # https://block.github.io/goose/ (also sets AGENT=goose, handled centrally)
    _AgentRecord("KIRO", "kiro"),  # https://kiro.dev/ (Amazon)
    _AgentRecord("OPENCLAW_SHELL", "openclaw"),  # https://github.com/anthropics/openclaw
    _AgentRecord("OPENCODE", "opencode"),  # https://github.com/opencode-ai/opencode
    _AgentRecord(
        "VSCODE_AGENT", "vscode-agent"
    ),  # Set by VS Code 1.121+ for agent-initiated terminal commands (https://code.visualstudio.com/updates/v1_121)
    _AgentRecord("WINDSURF_AGENT", "windsurf"),  # https://codeium.com/windsurf (Codeium)
]

# Private variable to store the detected agent provider. This value is computed
# at the first invocation of agent_provider() and is cached for subsequent calls.
# Sentinel: None = not yet computed, "" = computed but no agent found.
_agent_provider = None


def agent_provider() -> str:
    """Detect if running inside a known AI coding agent.

    Iterates the list of known agents. Each agent fires if its explicit,
    product-specific env var is set. If exactly one agent fired, returns its
    product name. If more than one fired, returns "multiple" (nested agents,
    e.g. a Cursor CLI subagent invoked by Claude Code, inherit env vars from
    every enclosing layer).

    Explicit agent env vars (e.g. CLAUDECODE, GOOSE_TERMINAL) always take
    precedence. The agents.md-standard AGENT=<name> env var and the Vercel
    AI_AGENT=<name> convention are only consulted as a fallback when no
    explicit matcher fired (see _agent_env_fallback).

    This means AGENT/AI_AGENT never contribute to the multi-agent signal: if
    any explicit matcher fires, they are ignored entirely, even when they name
    a different known product.

    Result is cached after first call.
    """
    global _agent_provider
    if _agent_provider is not None:
        return _agent_provider

    matches = [a.product for a in _KNOWN_AGENTS if a.env_var in os.environ]

    if len(matches) == 1:
        _agent_provider = matches[0]
    elif len(matches) > 1:
        _agent_provider = "multiple"
    else:
        _agent_provider = _agent_env_fallback()
    return _agent_provider


def _agent_env_fallback() -> str:
    """Return a sanitized, length-capped name from AGENT or AI_AGENT.

    AGENT (the agents.md standard) is preferred; AI_AGENT (the Vercel
    @vercel/detect-agent convention) is consulted only when AGENT is unset or
    empty. The value is passed through rather than categorized so that new
    names are propagated without updating the list of known agents. Returns ""
    if both are unset or empty.
    """
    v = os.environ.get("AGENT") or os.environ.get("AI_AGENT")
    if not v:
        return ""
    return _sanitize_agent_value(v)[:_MAX_AGENT_FALLBACK_LEN]


@dataclass(frozen=True)
class _MetaHarnessRecord:
    env_var: str
    product: str


# Known agent meta-harnesses, detected independently of agents (a meta-harness
# is not an agent). Keep in sync with databricks-sdk-go and databricks-sdk-java.
_KNOWN_META_HARNESSES: List[_MetaHarnessRecord] = [
    _MetaHarnessRecord("OMNIGENT", "omnigent"),  # https://github.com/omnigent-ai/omnigent
]

# None = not computed, "" = computed but no meta-harness found.
_meta_harness_provider = None


def meta_harness_provider() -> str:
    """Detect a known agent meta-harness by presence-only env var, else "".

    Returns "multiple" if more than one matched. Cached after the first call.
    """
    global _meta_harness_provider
    if _meta_harness_provider is not None:
        return _meta_harness_provider
    matches = [h.product for h in _KNOWN_META_HARNESSES if h.env_var in os.environ]
    if len(matches) == 1:
        _meta_harness_provider = matches[0]
    elif len(matches) > 1:
        _meta_harness_provider = "multiple"
    else:
        _meta_harness_provider = ""
    return _meta_harness_provider
