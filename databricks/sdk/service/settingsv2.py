# Code generated from OpenAPI specs by Databricks SDK Generator. DO NOT EDIT.
# ruff: noqa: F811, F841
# F401 is intentionally NOT covered: `make fmt` uses `ruff check --fix-only`
# to strip the fat-import header below; ignoring F401 would defeat that.

from __future__ import annotations
from dataclasses import dataclass
from enum import Enum
from typing import Dict, List, Any, Iterator, Optional


import logging

from databricks.sdk.service._internal import (
    _enum,
    _from_dict,
    _repeated_dict,
)


_LOG = logging.getLogger("databricks.sdk")


# all definitions in this file are in alphabetical order


@dataclass
class AibiDashboardEmbeddingAccessPolicy:
    access_policy_type: AibiDashboardEmbeddingAccessPolicyAccessPolicyType
    """Where AI/BI dashboards can be embedded: in any domain (ALLOW_ALL_DOMAINS), only in the approved
    domains configured for the workspace (ALLOW_APPROVED_DOMAINS), or nowhere (DENY_ALL_DOMAINS).
    Defaults to ALLOW_APPROVED_DOMAINS."""

    def as_dict(self) -> dict:
        """Serializes the AibiDashboardEmbeddingAccessPolicy into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.access_policy_type is not None:
            body["access_policy_type"] = self.access_policy_type.value
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the AibiDashboardEmbeddingAccessPolicy into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.access_policy_type is not None:
            body["access_policy_type"] = self.access_policy_type
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> AibiDashboardEmbeddingAccessPolicy:
        """Deserializes the AibiDashboardEmbeddingAccessPolicy from a dictionary."""
        return cls(
            access_policy_type=_enum(d, "access_policy_type", AibiDashboardEmbeddingAccessPolicyAccessPolicyType)
        )


class AibiDashboardEmbeddingAccessPolicyAccessPolicyType(Enum):
    ALLOW_ALL_DOMAINS = "ALLOW_ALL_DOMAINS"
    ALLOW_APPROVED_DOMAINS = "ALLOW_APPROVED_DOMAINS"
    DENY_ALL_DOMAINS = "DENY_ALL_DOMAINS"


@dataclass
class AibiDashboardEmbeddingApprovedDomains:
    approved_domains: Optional[List[str]] = None
    """Domains allowed to host embedded AI/BI dashboards. A leading wildcard allows every subdomain of
    a domain. The list applies, and can only be changed, while the embedding access policy is
    ALLOW_APPROVED_DOMAINS."""

    def as_dict(self) -> dict:
        """Serializes the AibiDashboardEmbeddingApprovedDomains into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.approved_domains:
            body["approved_domains"] = [v for v in self.approved_domains]
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the AibiDashboardEmbeddingApprovedDomains into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.approved_domains:
            body["approved_domains"] = self.approved_domains
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> AibiDashboardEmbeddingApprovedDomains:
        """Deserializes the AibiDashboardEmbeddingApprovedDomains from a dictionary."""
        return cls(approved_domains=d.get("approved_domains", None))


@dataclass
class AllowedAppsUserApiScopesMessage:
    allowed_scopes: Optional[List[str]] = None
    """OAuth scopes that app developers can request when an app acts on behalf of a user. A list with
    the single entry * allows every supported scope and cannot be combined with other scopes. An
    empty list disables user authorization for apps."""

    def as_dict(self) -> dict:
        """Serializes the AllowedAppsUserApiScopesMessage into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.allowed_scopes:
            body["allowed_scopes"] = [v for v in self.allowed_scopes]
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the AllowedAppsUserApiScopesMessage into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.allowed_scopes:
            body["allowed_scopes"] = self.allowed_scopes
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> AllowedAppsUserApiScopesMessage:
        """Deserializes the AllowedAppsUserApiScopesMessage from a dictionary."""
        return cls(allowed_scopes=d.get("allowed_scopes", None))


@dataclass
class BooleanMessage:
    value: Optional[bool] = None

    def as_dict(self) -> dict:
        """Serializes the BooleanMessage into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.value is not None:
            body["value"] = self.value
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the BooleanMessage into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.value is not None:
            body["value"] = self.value
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> BooleanMessage:
        """Deserializes the BooleanMessage from a dictionary."""
        return cls(value=d.get("value", None))


@dataclass
class ClusterAutoRestartMessage:
    can_toggle: Optional[bool] = None
    """Whether the workspace can change the enabled state. Databricks computes this value: it is false
    when the compliance security profile forces the feature on or when the workspace lacks the
    Enhanced Security and Compliance entitlement. A value sent in an update request has no effect."""

    enabled: Optional[bool] = None
    """Whether automatic cluster update is enabled for the workspace. The effective value is always
    true while the compliance security profile is enabled on the workspace."""

    enablement_details: Optional[ClusterAutoRestartMessageEnablementDetails] = None
    """Why the feature is forced on or unavailable. Databricks sets these details for information only;
    they do not determine whether the feature is enabled."""

    maintenance_window: Optional[ClusterAutoRestartMessageMaintenanceWindow] = None
    """When the maintenance window runs. When unset, it defaults to the first Sunday of every month at
    01:00 UTC."""

    restart_even_if_no_updates_available: Optional[bool] = None
    """Whether compute resources restart during every maintenance window even when no update is
    available. When false, they restart only when an update is available."""

    def as_dict(self) -> dict:
        """Serializes the ClusterAutoRestartMessage into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.can_toggle is not None:
            body["can_toggle"] = self.can_toggle
        if self.enabled is not None:
            body["enabled"] = self.enabled
        if self.enablement_details:
            body["enablement_details"] = self.enablement_details.as_dict()
        if self.maintenance_window:
            body["maintenance_window"] = self.maintenance_window.as_dict()
        if self.restart_even_if_no_updates_available is not None:
            body["restart_even_if_no_updates_available"] = self.restart_even_if_no_updates_available
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the ClusterAutoRestartMessage into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.can_toggle is not None:
            body["can_toggle"] = self.can_toggle
        if self.enabled is not None:
            body["enabled"] = self.enabled
        if self.enablement_details:
            body["enablement_details"] = self.enablement_details
        if self.maintenance_window:
            body["maintenance_window"] = self.maintenance_window
        if self.restart_even_if_no_updates_available is not None:
            body["restart_even_if_no_updates_available"] = self.restart_even_if_no_updates_available
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> ClusterAutoRestartMessage:
        """Deserializes the ClusterAutoRestartMessage from a dictionary."""
        return cls(
            can_toggle=d.get("can_toggle", None),
            enabled=d.get("enabled", None),
            enablement_details=_from_dict(d, "enablement_details", ClusterAutoRestartMessageEnablementDetails),
            maintenance_window=_from_dict(d, "maintenance_window", ClusterAutoRestartMessageMaintenanceWindow),
            restart_even_if_no_updates_available=d.get("restart_even_if_no_updates_available", None),
        )


@dataclass
class ClusterAutoRestartMessageEnablementDetails:
    """Contains an information about the enablement status judging (e.g. whether the enterprise tier is
    enabled) This is only additional information that MUST NOT be used to decide whether the setting
    is enabled or not. This is intended to use only for purposes like showing an error message to
    the customer with the additional details. For example, using these details we can check why
    exactly the feature is disabled for this customer."""

    forced_for_compliance_mode: Optional[bool] = None
    """The feature is force enabled if compliance mode is active"""

    unavailable_for_disabled_entitlement: Optional[bool] = None
    """The feature is unavailable because the workspace does not have the Enhanced Security and
    Compliance entitlement."""

    unavailable_for_non_enterprise_tier: Optional[bool] = None
    """The feature is unavailable if the customer doesn't have enterprise tier"""

    def as_dict(self) -> dict:
        """Serializes the ClusterAutoRestartMessageEnablementDetails into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.forced_for_compliance_mode is not None:
            body["forced_for_compliance_mode"] = self.forced_for_compliance_mode
        if self.unavailable_for_disabled_entitlement is not None:
            body["unavailable_for_disabled_entitlement"] = self.unavailable_for_disabled_entitlement
        if self.unavailable_for_non_enterprise_tier is not None:
            body["unavailable_for_non_enterprise_tier"] = self.unavailable_for_non_enterprise_tier
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the ClusterAutoRestartMessageEnablementDetails into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.forced_for_compliance_mode is not None:
            body["forced_for_compliance_mode"] = self.forced_for_compliance_mode
        if self.unavailable_for_disabled_entitlement is not None:
            body["unavailable_for_disabled_entitlement"] = self.unavailable_for_disabled_entitlement
        if self.unavailable_for_non_enterprise_tier is not None:
            body["unavailable_for_non_enterprise_tier"] = self.unavailable_for_non_enterprise_tier
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> ClusterAutoRestartMessageEnablementDetails:
        """Deserializes the ClusterAutoRestartMessageEnablementDetails from a dictionary."""
        return cls(
            forced_for_compliance_mode=d.get("forced_for_compliance_mode", None),
            unavailable_for_disabled_entitlement=d.get("unavailable_for_disabled_entitlement", None),
            unavailable_for_non_enterprise_tier=d.get("unavailable_for_non_enterprise_tier", None),
        )


@dataclass
class ClusterAutoRestartMessageMaintenanceWindow:
    week_day_based_schedule: Optional[ClusterAutoRestartMessageMaintenanceWindowWeekDayBasedSchedule] = None
    """Schedule anchored to a day of the week, either every week or on given weeks of the month."""

    def as_dict(self) -> dict:
        """Serializes the ClusterAutoRestartMessageMaintenanceWindow into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.week_day_based_schedule:
            body["week_day_based_schedule"] = self.week_day_based_schedule.as_dict()
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the ClusterAutoRestartMessageMaintenanceWindow into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.week_day_based_schedule:
            body["week_day_based_schedule"] = self.week_day_based_schedule
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> ClusterAutoRestartMessageMaintenanceWindow:
        """Deserializes the ClusterAutoRestartMessageMaintenanceWindow from a dictionary."""
        return cls(
            week_day_based_schedule=_from_dict(
                d, "week_day_based_schedule", ClusterAutoRestartMessageMaintenanceWindowWeekDayBasedSchedule
            )
        )


class ClusterAutoRestartMessageMaintenanceWindowDayOfWeek(Enum):
    FRIDAY = "FRIDAY"
    MONDAY = "MONDAY"
    SATURDAY = "SATURDAY"
    SUNDAY = "SUNDAY"
    THURSDAY = "THURSDAY"
    TUESDAY = "TUESDAY"
    WEDNESDAY = "WEDNESDAY"


@dataclass
class ClusterAutoRestartMessageMaintenanceWindowWeekDayBasedSchedule:
    day_of_week: Optional[ClusterAutoRestartMessageMaintenanceWindowDayOfWeek] = None
    """Day of the week on which the maintenance window starts."""

    frequency: Optional[ClusterAutoRestartMessageMaintenanceWindowWeekDayFrequency] = None
    """How often the maintenance window occurs: every week, or only on the listed occurrences of the
    day of the week within each month."""

    window_start_time: Optional[ClusterAutoRestartMessageMaintenanceWindowWindowStartTime] = None
    """Time of day, in UTC, at which the maintenance window starts."""

    def as_dict(self) -> dict:
        """Serializes the ClusterAutoRestartMessageMaintenanceWindowWeekDayBasedSchedule into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.day_of_week is not None:
            body["day_of_week"] = self.day_of_week.value
        if self.frequency is not None:
            body["frequency"] = self.frequency.value
        if self.window_start_time:
            body["window_start_time"] = self.window_start_time.as_dict()
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the ClusterAutoRestartMessageMaintenanceWindowWeekDayBasedSchedule into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.day_of_week is not None:
            body["day_of_week"] = self.day_of_week
        if self.frequency is not None:
            body["frequency"] = self.frequency
        if self.window_start_time:
            body["window_start_time"] = self.window_start_time
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> ClusterAutoRestartMessageMaintenanceWindowWeekDayBasedSchedule:
        """Deserializes the ClusterAutoRestartMessageMaintenanceWindowWeekDayBasedSchedule from a dictionary."""
        return cls(
            day_of_week=_enum(d, "day_of_week", ClusterAutoRestartMessageMaintenanceWindowDayOfWeek),
            frequency=_enum(d, "frequency", ClusterAutoRestartMessageMaintenanceWindowWeekDayFrequency),
            window_start_time=_from_dict(
                d, "window_start_time", ClusterAutoRestartMessageMaintenanceWindowWindowStartTime
            ),
        )


class ClusterAutoRestartMessageMaintenanceWindowWeekDayFrequency(Enum):
    EVERY_WEEK = "EVERY_WEEK"
    FIRST_AND_THIRD_OF_MONTH = "FIRST_AND_THIRD_OF_MONTH"
    FIRST_OF_MONTH = "FIRST_OF_MONTH"
    FOURTH_OF_MONTH = "FOURTH_OF_MONTH"
    SECOND_AND_FOURTH_OF_MONTH = "SECOND_AND_FOURTH_OF_MONTH"
    SECOND_OF_MONTH = "SECOND_OF_MONTH"
    THIRD_OF_MONTH = "THIRD_OF_MONTH"


@dataclass
class ClusterAutoRestartMessageMaintenanceWindowWindowStartTime:
    hours: Optional[int] = None
    """Hour of the day on a 24-hour clock."""

    minutes: Optional[int] = None
    """Minute of the hour."""

    def as_dict(self) -> dict:
        """Serializes the ClusterAutoRestartMessageMaintenanceWindowWindowStartTime into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.hours is not None:
            body["hours"] = self.hours
        if self.minutes is not None:
            body["minutes"] = self.minutes
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the ClusterAutoRestartMessageMaintenanceWindowWindowStartTime into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.hours is not None:
            body["hours"] = self.hours
        if self.minutes is not None:
            body["minutes"] = self.minutes
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> ClusterAutoRestartMessageMaintenanceWindowWindowStartTime:
        """Deserializes the ClusterAutoRestartMessageMaintenanceWindowWindowStartTime from a dictionary."""
        return cls(hours=d.get("hours", None), minutes=d.get("minutes", None))


@dataclass
class CollaborationPlatformConnectivityMessage:
    """Controls which external collaboration platforms (Slack, Microsoft Teams) can connect to a
    workspace. Defaults to ALLOW_ALL."""

    connectivity: CollaborationPlatformConnectivityMessageConnectivity

    def as_dict(self) -> dict:
        """Serializes the CollaborationPlatformConnectivityMessage into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.connectivity is not None:
            body["connectivity"] = self.connectivity.value
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the CollaborationPlatformConnectivityMessage into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.connectivity is not None:
            body["connectivity"] = self.connectivity
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> CollaborationPlatformConnectivityMessage:
        """Deserializes the CollaborationPlatformConnectivityMessage from a dictionary."""
        return cls(connectivity=_enum(d, "connectivity", CollaborationPlatformConnectivityMessageConnectivity))


class CollaborationPlatformConnectivityMessageConnectivity(Enum):
    ALLOW_ALL = "ALLOW_ALL"
    ALLOW_SLACK = "ALLOW_SLACK"
    ALLOW_TEAMS = "ALLOW_TEAMS"
    DENY_ALL = "DENY_ALL"


@dataclass
class DashboardTheme:
    """Theme settings for customizing AI/BI dashboard UI, including visualization colors, font colors,
    background colors, and more."""

    axis_line_color: Optional[DashboardThemeDashboardThemeColor] = None
    """Color of the zero-value grid line, making it visually distinct from other grid lines."""

    canvas_background_color: Optional[DashboardThemeDashboardThemeColor] = None
    """The background color of the dashboard canvas."""

    continuous_gradient: Optional[DashboardThemeContinuousGradient] = None
    """The continuous gradient configuration for the dashboard."""

    font_color: Optional[DashboardThemeDashboardThemeColor] = None
    """The default font color applied to all text in the dashboard. Superseded by
    font_settings.base.font_color when font_settings is set. More specific font settings in turn
    override base."""

    font_family: Optional[str] = None
    """Font family to customize all text within the dashboard. Unsupported font names fall back to the
    default font. Superseded by font_settings.base.font_family when font_settings is set."""

    font_settings: Optional[DashboardThemeFontSettings] = None
    """The per-category typography overrides for the dashboard."""

    grid_line_color: Optional[DashboardThemeDashboardThemeColor] = None
    """Color of chart grid lines in visualizations (horizontal and vertical guide lines)."""

    mark_corner_radius: Optional[int] = None
    """The corner radius in pixels for rectangular marks in visualizations (bars, columns, histogram
    bins, etc.)."""

    selection_color: Optional[DashboardThemeDashboardThemeColor] = None
    """The highlight color for selected elements in widgets."""

    sentiment_colors: Optional[DashboardThemeSentimentColors] = None
    """The sentiment color palette for the dashboard."""

    text_box_vertical_align: Optional[DashboardThemeVerticalAlign] = None
    """The default vertical alignment for all text box widgets in the dashboard. Individual text box
    widgets can override this."""

    visualization_color_01: Optional[str] = None
    """Color palette for visualizations. Colors are applied in order (visualization_color_01,
    visualization_color_02, etc.). Invalid color values are preserved but ignored during rendering."""

    visualization_color_02: Optional[str] = None
    """The color at position 2 in the visualization color palette."""

    visualization_color_03: Optional[str] = None
    """The color at position 3 in the visualization color palette."""

    visualization_color_04: Optional[str] = None
    """The color at position 4 in the visualization color palette."""

    visualization_color_05: Optional[str] = None
    """The color at position 5 in the visualization color palette."""

    visualization_color_06: Optional[str] = None
    """The color at position 6 in the visualization color palette."""

    visualization_color_07: Optional[str] = None
    """The color at position 7 in the visualization color palette."""

    visualization_color_08: Optional[str] = None
    """The color at position 8 in the visualization color palette."""

    visualization_color_09: Optional[str] = None
    """The color at position 9 in the visualization color palette."""

    visualization_color_10: Optional[str] = None
    """The color at position 10 in the visualization color palette."""

    visualization_color_11: Optional[str] = None
    """The color at position 11 in the visualization color palette."""

    visualization_color_12: Optional[str] = None
    """The color at position 12 in the visualization color palette."""

    visualization_color_13: Optional[str] = None
    """The color at position 13 in the visualization color palette."""

    visualization_color_14: Optional[str] = None
    """The color at position 14 in the visualization color palette."""

    visualization_color_15: Optional[str] = None
    """The color at position 15 in the visualization color palette."""

    visualization_color_16: Optional[str] = None
    """The color at position 16 in the visualization color palette."""

    visualization_color_17: Optional[str] = None
    """The color at position 17 in the visualization color palette."""

    visualization_color_18: Optional[str] = None
    """The color at position 18 in the visualization color palette."""

    visualization_color_19: Optional[str] = None
    """The color at position 19 in the visualization color palette."""

    visualization_color_20: Optional[str] = None
    """The color at position 20 in the visualization color palette."""

    widget_background_color: Optional[DashboardThemeDashboardThemeColor] = None
    """The background color of widgets."""

    widget_border_color: Optional[DashboardThemeDashboardThemeColor] = None
    """The border color of widgets."""

    widget_corner_radius: Optional[int] = None
    """The widget border radius in pixels."""

    widget_header_alignment: Optional[DashboardThemeAlignment] = None
    """Alignment setting for all widget titles and descriptions at the dashboard level."""

    widget_margin: Optional[int] = None
    """The gap between widgets in pixels."""

    widget_padding: Optional[int] = None
    """The content padding inside each widget in pixels."""

    widget_shadow: Optional[int] = None
    """The shadow intensity level applied to widgets (0 = no shadow, 100 = maximum). The actual CSS
    box-shadow is computed at render time from this value, factoring in background colors and color
    mode."""

    def as_dict(self) -> dict:
        """Serializes the DashboardTheme into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.axis_line_color:
            body["axis_line_color"] = self.axis_line_color.as_dict()
        if self.canvas_background_color:
            body["canvas_background_color"] = self.canvas_background_color.as_dict()
        if self.continuous_gradient:
            body["continuous_gradient"] = self.continuous_gradient.as_dict()
        if self.font_color:
            body["font_color"] = self.font_color.as_dict()
        if self.font_family is not None:
            body["font_family"] = self.font_family
        if self.font_settings:
            body["font_settings"] = self.font_settings.as_dict()
        if self.grid_line_color:
            body["grid_line_color"] = self.grid_line_color.as_dict()
        if self.mark_corner_radius is not None:
            body["mark_corner_radius"] = self.mark_corner_radius
        if self.selection_color:
            body["selection_color"] = self.selection_color.as_dict()
        if self.sentiment_colors:
            body["sentiment_colors"] = self.sentiment_colors.as_dict()
        if self.text_box_vertical_align is not None:
            body["text_box_vertical_align"] = self.text_box_vertical_align.value
        if self.visualization_color_01 is not None:
            body["visualization_color_01"] = self.visualization_color_01
        if self.visualization_color_02 is not None:
            body["visualization_color_02"] = self.visualization_color_02
        if self.visualization_color_03 is not None:
            body["visualization_color_03"] = self.visualization_color_03
        if self.visualization_color_04 is not None:
            body["visualization_color_04"] = self.visualization_color_04
        if self.visualization_color_05 is not None:
            body["visualization_color_05"] = self.visualization_color_05
        if self.visualization_color_06 is not None:
            body["visualization_color_06"] = self.visualization_color_06
        if self.visualization_color_07 is not None:
            body["visualization_color_07"] = self.visualization_color_07
        if self.visualization_color_08 is not None:
            body["visualization_color_08"] = self.visualization_color_08
        if self.visualization_color_09 is not None:
            body["visualization_color_09"] = self.visualization_color_09
        if self.visualization_color_10 is not None:
            body["visualization_color_10"] = self.visualization_color_10
        if self.visualization_color_11 is not None:
            body["visualization_color_11"] = self.visualization_color_11
        if self.visualization_color_12 is not None:
            body["visualization_color_12"] = self.visualization_color_12
        if self.visualization_color_13 is not None:
            body["visualization_color_13"] = self.visualization_color_13
        if self.visualization_color_14 is not None:
            body["visualization_color_14"] = self.visualization_color_14
        if self.visualization_color_15 is not None:
            body["visualization_color_15"] = self.visualization_color_15
        if self.visualization_color_16 is not None:
            body["visualization_color_16"] = self.visualization_color_16
        if self.visualization_color_17 is not None:
            body["visualization_color_17"] = self.visualization_color_17
        if self.visualization_color_18 is not None:
            body["visualization_color_18"] = self.visualization_color_18
        if self.visualization_color_19 is not None:
            body["visualization_color_19"] = self.visualization_color_19
        if self.visualization_color_20 is not None:
            body["visualization_color_20"] = self.visualization_color_20
        if self.widget_background_color:
            body["widget_background_color"] = self.widget_background_color.as_dict()
        if self.widget_border_color:
            body["widget_border_color"] = self.widget_border_color.as_dict()
        if self.widget_corner_radius is not None:
            body["widget_corner_radius"] = self.widget_corner_radius
        if self.widget_header_alignment is not None:
            body["widget_header_alignment"] = self.widget_header_alignment.value
        if self.widget_margin is not None:
            body["widget_margin"] = self.widget_margin
        if self.widget_padding is not None:
            body["widget_padding"] = self.widget_padding
        if self.widget_shadow is not None:
            body["widget_shadow"] = self.widget_shadow
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the DashboardTheme into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.axis_line_color:
            body["axis_line_color"] = self.axis_line_color
        if self.canvas_background_color:
            body["canvas_background_color"] = self.canvas_background_color
        if self.continuous_gradient:
            body["continuous_gradient"] = self.continuous_gradient
        if self.font_color:
            body["font_color"] = self.font_color
        if self.font_family is not None:
            body["font_family"] = self.font_family
        if self.font_settings:
            body["font_settings"] = self.font_settings
        if self.grid_line_color:
            body["grid_line_color"] = self.grid_line_color
        if self.mark_corner_radius is not None:
            body["mark_corner_radius"] = self.mark_corner_radius
        if self.selection_color:
            body["selection_color"] = self.selection_color
        if self.sentiment_colors:
            body["sentiment_colors"] = self.sentiment_colors
        if self.text_box_vertical_align is not None:
            body["text_box_vertical_align"] = self.text_box_vertical_align
        if self.visualization_color_01 is not None:
            body["visualization_color_01"] = self.visualization_color_01
        if self.visualization_color_02 is not None:
            body["visualization_color_02"] = self.visualization_color_02
        if self.visualization_color_03 is not None:
            body["visualization_color_03"] = self.visualization_color_03
        if self.visualization_color_04 is not None:
            body["visualization_color_04"] = self.visualization_color_04
        if self.visualization_color_05 is not None:
            body["visualization_color_05"] = self.visualization_color_05
        if self.visualization_color_06 is not None:
            body["visualization_color_06"] = self.visualization_color_06
        if self.visualization_color_07 is not None:
            body["visualization_color_07"] = self.visualization_color_07
        if self.visualization_color_08 is not None:
            body["visualization_color_08"] = self.visualization_color_08
        if self.visualization_color_09 is not None:
            body["visualization_color_09"] = self.visualization_color_09
        if self.visualization_color_10 is not None:
            body["visualization_color_10"] = self.visualization_color_10
        if self.visualization_color_11 is not None:
            body["visualization_color_11"] = self.visualization_color_11
        if self.visualization_color_12 is not None:
            body["visualization_color_12"] = self.visualization_color_12
        if self.visualization_color_13 is not None:
            body["visualization_color_13"] = self.visualization_color_13
        if self.visualization_color_14 is not None:
            body["visualization_color_14"] = self.visualization_color_14
        if self.visualization_color_15 is not None:
            body["visualization_color_15"] = self.visualization_color_15
        if self.visualization_color_16 is not None:
            body["visualization_color_16"] = self.visualization_color_16
        if self.visualization_color_17 is not None:
            body["visualization_color_17"] = self.visualization_color_17
        if self.visualization_color_18 is not None:
            body["visualization_color_18"] = self.visualization_color_18
        if self.visualization_color_19 is not None:
            body["visualization_color_19"] = self.visualization_color_19
        if self.visualization_color_20 is not None:
            body["visualization_color_20"] = self.visualization_color_20
        if self.widget_background_color:
            body["widget_background_color"] = self.widget_background_color
        if self.widget_border_color:
            body["widget_border_color"] = self.widget_border_color
        if self.widget_corner_radius is not None:
            body["widget_corner_radius"] = self.widget_corner_radius
        if self.widget_header_alignment is not None:
            body["widget_header_alignment"] = self.widget_header_alignment
        if self.widget_margin is not None:
            body["widget_margin"] = self.widget_margin
        if self.widget_padding is not None:
            body["widget_padding"] = self.widget_padding
        if self.widget_shadow is not None:
            body["widget_shadow"] = self.widget_shadow
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> DashboardTheme:
        """Deserializes the DashboardTheme from a dictionary."""
        return cls(
            axis_line_color=_from_dict(d, "axis_line_color", DashboardThemeDashboardThemeColor),
            canvas_background_color=_from_dict(d, "canvas_background_color", DashboardThemeDashboardThemeColor),
            continuous_gradient=_from_dict(d, "continuous_gradient", DashboardThemeContinuousGradient),
            font_color=_from_dict(d, "font_color", DashboardThemeDashboardThemeColor),
            font_family=d.get("font_family", None),
            font_settings=_from_dict(d, "font_settings", DashboardThemeFontSettings),
            grid_line_color=_from_dict(d, "grid_line_color", DashboardThemeDashboardThemeColor),
            mark_corner_radius=d.get("mark_corner_radius", None),
            selection_color=_from_dict(d, "selection_color", DashboardThemeDashboardThemeColor),
            sentiment_colors=_from_dict(d, "sentiment_colors", DashboardThemeSentimentColors),
            text_box_vertical_align=_enum(d, "text_box_vertical_align", DashboardThemeVerticalAlign),
            visualization_color_01=d.get("visualization_color_01", None),
            visualization_color_02=d.get("visualization_color_02", None),
            visualization_color_03=d.get("visualization_color_03", None),
            visualization_color_04=d.get("visualization_color_04", None),
            visualization_color_05=d.get("visualization_color_05", None),
            visualization_color_06=d.get("visualization_color_06", None),
            visualization_color_07=d.get("visualization_color_07", None),
            visualization_color_08=d.get("visualization_color_08", None),
            visualization_color_09=d.get("visualization_color_09", None),
            visualization_color_10=d.get("visualization_color_10", None),
            visualization_color_11=d.get("visualization_color_11", None),
            visualization_color_12=d.get("visualization_color_12", None),
            visualization_color_13=d.get("visualization_color_13", None),
            visualization_color_14=d.get("visualization_color_14", None),
            visualization_color_15=d.get("visualization_color_15", None),
            visualization_color_16=d.get("visualization_color_16", None),
            visualization_color_17=d.get("visualization_color_17", None),
            visualization_color_18=d.get("visualization_color_18", None),
            visualization_color_19=d.get("visualization_color_19", None),
            visualization_color_20=d.get("visualization_color_20", None),
            widget_background_color=_from_dict(d, "widget_background_color", DashboardThemeDashboardThemeColor),
            widget_border_color=_from_dict(d, "widget_border_color", DashboardThemeDashboardThemeColor),
            widget_corner_radius=d.get("widget_corner_radius", None),
            widget_header_alignment=_enum(d, "widget_header_alignment", DashboardThemeAlignment),
            widget_margin=d.get("widget_margin", None),
            widget_padding=d.get("widget_padding", None),
            widget_shadow=d.get("widget_shadow", None),
        )


class DashboardThemeAlignment(Enum):
    """Horizontal alignment options for widget titles and descriptions."""

    CENTER = "CENTER"
    LEFT = "LEFT"
    RIGHT = "RIGHT"


@dataclass
class DashboardThemeContinuousGradient:
    """Configuration for continuous color gradients, with separate values for light and dark mode. Each
    mode's gradient can reference the visualization color palette via from_categorical_index, use a
    named color scheme, or define a custom sequential or diverging ramp."""

    dark_mode: Optional[DashboardThemeContinuousGradientGradientValue] = None
    """Gradient value used when the dashboard is rendered in dark mode."""

    light_mode: Optional[DashboardThemeContinuousGradientGradientValue] = None
    """Gradient value used when the dashboard is rendered in light mode."""

    def as_dict(self) -> dict:
        """Serializes the DashboardThemeContinuousGradient into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.dark_mode:
            body["dark_mode"] = self.dark_mode.as_dict()
        if self.light_mode:
            body["light_mode"] = self.light_mode.as_dict()
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the DashboardThemeContinuousGradient into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.dark_mode:
            body["dark_mode"] = self.dark_mode
        if self.light_mode:
            body["light_mode"] = self.light_mode
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> DashboardThemeContinuousGradient:
        """Deserializes the DashboardThemeContinuousGradient from a dictionary."""
        return cls(
            dark_mode=_from_dict(d, "dark_mode", DashboardThemeContinuousGradientGradientValue),
            light_mode=_from_dict(d, "light_mode", DashboardThemeContinuousGradientGradientValue),
        )


@dataclass
class DashboardThemeContinuousGradientCustomDivergingRamp:
    """A custom three-stop diverging gradient ramp."""

    end: Optional[DashboardThemeDashboardThemeColor] = None
    """The color at the end of the gradient (highest value)."""

    mid: Optional[DashboardThemeDashboardThemeColor] = None
    """The color at the midpoint of the gradient."""

    start: Optional[DashboardThemeDashboardThemeColor] = None
    """The color at the start of the gradient (lowest value)."""

    def as_dict(self) -> dict:
        """Serializes the DashboardThemeContinuousGradientCustomDivergingRamp into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.end:
            body["end"] = self.end.as_dict()
        if self.mid:
            body["mid"] = self.mid.as_dict()
        if self.start:
            body["start"] = self.start.as_dict()
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the DashboardThemeContinuousGradientCustomDivergingRamp into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.end:
            body["end"] = self.end
        if self.mid:
            body["mid"] = self.mid
        if self.start:
            body["start"] = self.start
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> DashboardThemeContinuousGradientCustomDivergingRamp:
        """Deserializes the DashboardThemeContinuousGradientCustomDivergingRamp from a dictionary."""
        return cls(
            end=_from_dict(d, "end", DashboardThemeDashboardThemeColor),
            mid=_from_dict(d, "mid", DashboardThemeDashboardThemeColor),
            start=_from_dict(d, "start", DashboardThemeDashboardThemeColor),
        )


@dataclass
class DashboardThemeContinuousGradientCustomSequentialRamp:
    """A custom two-stop sequential gradient ramp."""

    end: Optional[DashboardThemeDashboardThemeColor] = None
    """The color at the end of the gradient (highest value)."""

    start: Optional[DashboardThemeDashboardThemeColor] = None
    """The color at the start of the gradient (lowest value)."""

    def as_dict(self) -> dict:
        """Serializes the DashboardThemeContinuousGradientCustomSequentialRamp into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.end:
            body["end"] = self.end.as_dict()
        if self.start:
            body["start"] = self.start.as_dict()
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the DashboardThemeContinuousGradientCustomSequentialRamp into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.end:
            body["end"] = self.end
        if self.start:
            body["start"] = self.start
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> DashboardThemeContinuousGradientCustomSequentialRamp:
        """Deserializes the DashboardThemeContinuousGradientCustomSequentialRamp from a dictionary."""
        return cls(
            end=_from_dict(d, "end", DashboardThemeDashboardThemeColor),
            start=_from_dict(d, "start", DashboardThemeDashboardThemeColor),
        )


@dataclass
class DashboardThemeContinuousGradientGradientValue:
    """The gradient for one color mode. Set at most one field."""

    color: Optional[str] = None
    """A static color string (for example, '#FF0000')."""

    color_scheme: Optional[str] = None
    """A named color scheme (for example, 'blues', 'viridis', 'spectral')."""

    custom_diverging: Optional[DashboardThemeContinuousGradientCustomDivergingRamp] = None
    """A custom three-stop diverging gradient."""

    custom_sequential: Optional[DashboardThemeContinuousGradientCustomSequentialRamp] = None
    """A custom two-stop sequential gradient."""

    from_categorical_index: Optional[int] = None
    """A 0-based index into the visualization color palette, where 0 is visualization_color_01. Valid
    values are 0 to 19."""

    def as_dict(self) -> dict:
        """Serializes the DashboardThemeContinuousGradientGradientValue into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.color is not None:
            body["color"] = self.color
        if self.color_scheme is not None:
            body["color_scheme"] = self.color_scheme
        if self.custom_diverging:
            body["custom_diverging"] = self.custom_diverging.as_dict()
        if self.custom_sequential:
            body["custom_sequential"] = self.custom_sequential.as_dict()
        if self.from_categorical_index is not None:
            body["from_categorical_index"] = self.from_categorical_index
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the DashboardThemeContinuousGradientGradientValue into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.color is not None:
            body["color"] = self.color
        if self.color_scheme is not None:
            body["color_scheme"] = self.color_scheme
        if self.custom_diverging:
            body["custom_diverging"] = self.custom_diverging
        if self.custom_sequential:
            body["custom_sequential"] = self.custom_sequential
        if self.from_categorical_index is not None:
            body["from_categorical_index"] = self.from_categorical_index
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> DashboardThemeContinuousGradientGradientValue:
        """Deserializes the DashboardThemeContinuousGradientGradientValue from a dictionary."""
        return cls(
            color=d.get("color", None),
            color_scheme=d.get("color_scheme", None),
            custom_diverging=_from_dict(d, "custom_diverging", DashboardThemeContinuousGradientCustomDivergingRamp),
            custom_sequential=_from_dict(d, "custom_sequential", DashboardThemeContinuousGradientCustomSequentialRamp),
            from_categorical_index=d.get("from_categorical_index", None),
        )


@dataclass
class DashboardThemeDashboardThemeColor:
    """Represents a color value with optional overrides for light and dark modes. Authors can customize
    colors separately to cater to each mode, based on the viewer's user-level theme preference."""

    dark: Optional[str] = None
    """The color used when the dashboard is rendered in dark mode (for example, '#FF0000')."""

    light: Optional[str] = None
    """The color used when the dashboard is rendered in light mode (for example, '#FF0000')."""

    def as_dict(self) -> dict:
        """Serializes the DashboardThemeDashboardThemeColor into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.dark is not None:
            body["dark"] = self.dark
        if self.light is not None:
            body["light"] = self.light
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the DashboardThemeDashboardThemeColor into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.dark is not None:
            body["dark"] = self.dark
        if self.light is not None:
            body["light"] = self.light
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> DashboardThemeDashboardThemeColor:
        """Deserializes the DashboardThemeDashboardThemeColor from a dictionary."""
        return cls(dark=d.get("dark", None), light=d.get("light", None))


@dataclass
class DashboardThemeFontConfig:
    """Defines the typography settings for a single text category."""

    font_color: Optional[DashboardThemeDashboardThemeColor] = None
    """The font color applied to text in this category."""

    font_family: Optional[str] = None
    """The font family name used for text in this category."""

    font_size: Optional[int] = None
    """The font size in pixels."""

    font_style: Optional[DashboardThemeFontStyle] = None
    """The font style (slant) applied to text in this category."""

    font_weight: Optional[int] = None
    """The font weight value (for example, 400 for normal, 700 for bold)."""

    text_case: Optional[DashboardThemeTextCase] = None
    """The text case transformation applied to text in this category."""

    text_decoration: Optional[DashboardThemeTextDecoration] = None
    """The text decoration applied to text in this category."""

    def as_dict(self) -> dict:
        """Serializes the DashboardThemeFontConfig into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.font_color:
            body["font_color"] = self.font_color.as_dict()
        if self.font_family is not None:
            body["font_family"] = self.font_family
        if self.font_size is not None:
            body["font_size"] = self.font_size
        if self.font_style is not None:
            body["font_style"] = self.font_style.value
        if self.font_weight is not None:
            body["font_weight"] = self.font_weight
        if self.text_case is not None:
            body["text_case"] = self.text_case.value
        if self.text_decoration is not None:
            body["text_decoration"] = self.text_decoration.value
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the DashboardThemeFontConfig into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.font_color:
            body["font_color"] = self.font_color
        if self.font_family is not None:
            body["font_family"] = self.font_family
        if self.font_size is not None:
            body["font_size"] = self.font_size
        if self.font_style is not None:
            body["font_style"] = self.font_style
        if self.font_weight is not None:
            body["font_weight"] = self.font_weight
        if self.text_case is not None:
            body["text_case"] = self.text_case
        if self.text_decoration is not None:
            body["text_decoration"] = self.text_decoration
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> DashboardThemeFontConfig:
        """Deserializes the DashboardThemeFontConfig from a dictionary."""
        return cls(
            font_color=_from_dict(d, "font_color", DashboardThemeDashboardThemeColor),
            font_family=d.get("font_family", None),
            font_size=d.get("font_size", None),
            font_style=_enum(d, "font_style", DashboardThemeFontStyle),
            font_weight=d.get("font_weight", None),
            text_case=_enum(d, "text_case", DashboardThemeTextCase),
            text_decoration=_enum(d, "text_decoration", DashboardThemeTextDecoration),
        )


@dataclass
class DashboardThemeFontSettings:
    """Per-category typography overrides. When font_settings.base is set, it takes precedence over the
    top-level font_family and font_color. More specific categories (widget_title,
    widget_description, field_title, field_value) in turn override base."""

    base: Optional[DashboardThemeFontConfig] = None
    """The default font config applied to all text unless overridden by a more specific category."""

    field_title: Optional[DashboardThemeFontConfig] = None
    """The font config applied to field titles (for example, axis titles, table heading titles)."""

    field_value: Optional[DashboardThemeFontConfig] = None
    """The font config applied to field values (for example, axis tick labels, table cell values,
    tooltip values)."""

    widget_description: Optional[DashboardThemeFontConfig] = None
    """The font config applied to widget descriptions."""

    widget_title: Optional[DashboardThemeFontConfig] = None
    """The font config applied to widget titles."""

    def as_dict(self) -> dict:
        """Serializes the DashboardThemeFontSettings into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.base:
            body["base"] = self.base.as_dict()
        if self.field_title:
            body["field_title"] = self.field_title.as_dict()
        if self.field_value:
            body["field_value"] = self.field_value.as_dict()
        if self.widget_description:
            body["widget_description"] = self.widget_description.as_dict()
        if self.widget_title:
            body["widget_title"] = self.widget_title.as_dict()
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the DashboardThemeFontSettings into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.base:
            body["base"] = self.base
        if self.field_title:
            body["field_title"] = self.field_title
        if self.field_value:
            body["field_value"] = self.field_value
        if self.widget_description:
            body["widget_description"] = self.widget_description
        if self.widget_title:
            body["widget_title"] = self.widget_title
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> DashboardThemeFontSettings:
        """Deserializes the DashboardThemeFontSettings from a dictionary."""
        return cls(
            base=_from_dict(d, "base", DashboardThemeFontConfig),
            field_title=_from_dict(d, "field_title", DashboardThemeFontConfig),
            field_value=_from_dict(d, "field_value", DashboardThemeFontConfig),
            widget_description=_from_dict(d, "widget_description", DashboardThemeFontConfig),
            widget_title=_from_dict(d, "widget_title", DashboardThemeFontConfig),
        )


class DashboardThemeFontStyle(Enum):
    """Defines the font style (slant) applied to rendered text."""

    FONT_STYLE_ITALIC = "FONT_STYLE_ITALIC"
    FONT_STYLE_NORMAL = "FONT_STYLE_NORMAL"


@dataclass
class DashboardThemeSentimentColors:
    """Shared sentiment colors reusable across visualizations, primarily for conditional formatting,
    ensuring consistent positive, negative, and neutral meaning throughout the dashboard."""

    negative: Optional[DashboardThemeDashboardThemeColor] = None
    """The color applied to negative sentiment values."""

    neutral: Optional[DashboardThemeDashboardThemeColor] = None
    """The color applied to neutral sentiment values."""

    positive: Optional[DashboardThemeDashboardThemeColor] = None
    """The color applied to positive sentiment values."""

    def as_dict(self) -> dict:
        """Serializes the DashboardThemeSentimentColors into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.negative:
            body["negative"] = self.negative.as_dict()
        if self.neutral:
            body["neutral"] = self.neutral.as_dict()
        if self.positive:
            body["positive"] = self.positive.as_dict()
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the DashboardThemeSentimentColors into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.negative:
            body["negative"] = self.negative
        if self.neutral:
            body["neutral"] = self.neutral
        if self.positive:
            body["positive"] = self.positive
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> DashboardThemeSentimentColors:
        """Deserializes the DashboardThemeSentimentColors from a dictionary."""
        return cls(
            negative=_from_dict(d, "negative", DashboardThemeDashboardThemeColor),
            neutral=_from_dict(d, "neutral", DashboardThemeDashboardThemeColor),
            positive=_from_dict(d, "positive", DashboardThemeDashboardThemeColor),
        )


class DashboardThemeTextCase(Enum):
    """Defines the text case transformation applied to rendered text."""

    TEXT_CASE_CAPITALIZE = "TEXT_CASE_CAPITALIZE"
    TEXT_CASE_LOWERCASE = "TEXT_CASE_LOWERCASE"
    TEXT_CASE_UPPERCASE = "TEXT_CASE_UPPERCASE"


class DashboardThemeTextDecoration(Enum):
    """Defines the decoration line applied to rendered text."""

    TEXT_DECORATION_NONE = "TEXT_DECORATION_NONE"
    TEXT_DECORATION_UNDERLINE = "TEXT_DECORATION_UNDERLINE"


class DashboardThemeVerticalAlign(Enum):
    """Vertical alignment options for text box content."""

    VERTICAL_ALIGN_BOTTOM = "VERTICAL_ALIGN_BOTTOM"
    VERTICAL_ALIGN_CENTER = "VERTICAL_ALIGN_CENTER"
    VERTICAL_ALIGN_TOP = "VERTICAL_ALIGN_TOP"


@dataclass
class IntegerMessage:
    value: Optional[int] = None

    def as_dict(self) -> dict:
        """Serializes the IntegerMessage into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.value is not None:
            body["value"] = self.value
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the IntegerMessage into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.value is not None:
            body["value"] = self.value
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> IntegerMessage:
        """Deserializes the IntegerMessage from a dictionary."""
        return cls(value=d.get("value", None))


@dataclass
class ListAccountSettingsMetadataResponse:
    next_page_token: Optional[str] = None
    """A token that can be sent as ``page_token`` to retrieve the next page. If this field is omitted,
    there are no subsequent pages."""

    settings_metadata: Optional[List[SettingsMetadata]] = None
    """List of all settings available via public APIs and their metadata"""

    def as_dict(self) -> dict:
        """Serializes the ListAccountSettingsMetadataResponse into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.next_page_token is not None:
            body["next_page_token"] = self.next_page_token
        if self.settings_metadata:
            body["settings_metadata"] = [v.as_dict() for v in self.settings_metadata]
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the ListAccountSettingsMetadataResponse into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.next_page_token is not None:
            body["next_page_token"] = self.next_page_token
        if self.settings_metadata:
            body["settings_metadata"] = self.settings_metadata
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> ListAccountSettingsMetadataResponse:
        """Deserializes the ListAccountSettingsMetadataResponse from a dictionary."""
        return cls(
            next_page_token=d.get("next_page_token", None),
            settings_metadata=_repeated_dict(d, "settings_metadata", SettingsMetadata),
        )


@dataclass
class ListAccountUserPreferencesMetadataResponse:
    next_page_token: Optional[str] = None
    """A token that can be sent as ``page_token`` to retrieve the next page. If this field is omitted,
    there are no subsequent pages."""

    settings_metadata: Optional[List[SettingsMetadata]] = None
    """List of all settings available via public APIs and their metadata"""

    def as_dict(self) -> dict:
        """Serializes the ListAccountUserPreferencesMetadataResponse into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.next_page_token is not None:
            body["next_page_token"] = self.next_page_token
        if self.settings_metadata:
            body["settings_metadata"] = [v.as_dict() for v in self.settings_metadata]
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the ListAccountUserPreferencesMetadataResponse into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.next_page_token is not None:
            body["next_page_token"] = self.next_page_token
        if self.settings_metadata:
            body["settings_metadata"] = self.settings_metadata
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> ListAccountUserPreferencesMetadataResponse:
        """Deserializes the ListAccountUserPreferencesMetadataResponse from a dictionary."""
        return cls(
            next_page_token=d.get("next_page_token", None),
            settings_metadata=_repeated_dict(d, "settings_metadata", SettingsMetadata),
        )


@dataclass
class ListWorkspaceSettingsMetadataResponse:
    next_page_token: Optional[str] = None
    """A token that can be sent as ``page_token`` to retrieve the next page. If this field is omitted,
    there are no subsequent pages."""

    settings_metadata: Optional[List[SettingsMetadata]] = None
    """List of all settings available via public APIs and their metadata"""

    def as_dict(self) -> dict:
        """Serializes the ListWorkspaceSettingsMetadataResponse into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.next_page_token is not None:
            body["next_page_token"] = self.next_page_token
        if self.settings_metadata:
            body["settings_metadata"] = [v.as_dict() for v in self.settings_metadata]
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the ListWorkspaceSettingsMetadataResponse into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.next_page_token is not None:
            body["next_page_token"] = self.next_page_token
        if self.settings_metadata:
            body["settings_metadata"] = self.settings_metadata
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> ListWorkspaceSettingsMetadataResponse:
        """Deserializes the ListWorkspaceSettingsMetadataResponse from a dictionary."""
        return cls(
            next_page_token=d.get("next_page_token", None),
            settings_metadata=_repeated_dict(d, "settings_metadata", SettingsMetadata),
        )


@dataclass
class OperationalEmailCustomRecipientMessage:
    email: Optional[str] = None
    """Email address that receives this workspace's operational emails in addition to the workspace
    admins. Use a distribution list address to reach several people. An empty string clears the
    additional recipient."""

    def as_dict(self) -> dict:
        """Serializes the OperationalEmailCustomRecipientMessage into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.email is not None:
            body["email"] = self.email
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the OperationalEmailCustomRecipientMessage into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.email is not None:
            body["email"] = self.email
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> OperationalEmailCustomRecipientMessage:
        """Deserializes the OperationalEmailCustomRecipientMessage from a dictionary."""
        return cls(email=d.get("email", None))


@dataclass
class PersonalComputeMessage:
    value: Optional[PersonalComputeMessagePersonalComputeMessageEnum] = None
    """ON grants all users in all workspaces of the account access to the Personal Compute default
    policy. DELEGATE moves control to each workspace, where users or groups must be added to the
    policy's permissions before they can create compute with it."""

    def as_dict(self) -> dict:
        """Serializes the PersonalComputeMessage into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.value is not None:
            body["value"] = self.value.value
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the PersonalComputeMessage into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.value is not None:
            body["value"] = self.value
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> PersonalComputeMessage:
        """Deserializes the PersonalComputeMessage from a dictionary."""
        return cls(value=_enum(d, "value", PersonalComputeMessagePersonalComputeMessageEnum))


class PersonalComputeMessagePersonalComputeMessageEnum(Enum):
    """ON: Grants all users in all workspaces access to the Personal Compute default policy, allowing
    all users to create single-machine compute resources. DELEGATE: Moves access control for the
    Personal Compute default policy to individual workspaces and requires a workspace’s users or
    groups to be added to the ACLs of that workspace’s Personal Compute default policy before they
    will be able to create compute resources through that policy."""

    DELEGATE = "DELEGATE"
    ON = "ON"


class PreviewPhase(Enum):
    """Preview phase for settings that are feature previews. For settings that are not feature
    previews, the preview_phase field is left unset. Mirrors only the customer-facing phases
    surfaced in the UI; internal-only phases (DISABLED, DEV, UNDER_MIGRATION, LAUNCHED, etc.) are
    not exposed here."""

    BETA = "BETA"
    GA = "GA"
    GA_SOON = "GA_SOON"
    PRIVATE_PREVIEW = "PRIVATE_PREVIEW"
    PUBLIC_PREVIEW = "PUBLIC_PREVIEW"


@dataclass
class ReposAllowListPermissionMessage:
    permission: ReposAllowListPermissionMessagePermission

    def as_dict(self) -> dict:
        """Serializes the ReposAllowListPermissionMessage into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.permission is not None:
            body["permission"] = self.permission.value
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the ReposAllowListPermissionMessage into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.permission is not None:
            body["permission"] = self.permission
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> ReposAllowListPermissionMessage:
        """Deserializes the ReposAllowListPermissionMessage from a dictionary."""
        return cls(permission=_enum(d, "permission", ReposAllowListPermissionMessagePermission))


class ReposAllowListPermissionMessagePermission(Enum):
    ALLOWLISTED_CLONE_COMMIT_PUSH = "ALLOWLISTED_CLONE_COMMIT_PUSH"
    ALLOWLISTED_COMMIT_PUSH = "ALLOWLISTED_COMMIT_PUSH"
    ALL_REPOS = "ALL_REPOS"


@dataclass
class RestrictWorkspaceAdminsMessage:
    status: RestrictWorkspaceAdminsMessageStatus
    """Controls what workspace admins can do with service principal tokens and job identities. With
    ALLOW_ALL, workspace admins can create personal access tokens on behalf of any service principal
    in the workspace, change a job owner to any workspace user, and set a job's run_as identity to
    any workspace user or to a service principal they have the Service Principal User role on. With
    RESTRICT_TOKENS_AND_JOB_RUN_AS, they can only create tokens for service principals they have the
    Service Principal User role on, change a job owner to themselves, and set run_as to themselves
    or to a service principal they have that role on."""

    disable_domain_creation: Optional[bool] = None
    """When true, workspace admins cannot create discovery domains. ALLOW_ALL status does not override
    this; they are independent."""

    disable_gov_tag_creation: Optional[bool] = None
    """When true, workspace admins cannot create governance tags. ALLOW_ALL status does not override
    this; they are independent."""

    def as_dict(self) -> dict:
        """Serializes the RestrictWorkspaceAdminsMessage into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.disable_domain_creation is not None:
            body["disable_domain_creation"] = self.disable_domain_creation
        if self.disable_gov_tag_creation is not None:
            body["disable_gov_tag_creation"] = self.disable_gov_tag_creation
        if self.status is not None:
            body["status"] = self.status.value
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the RestrictWorkspaceAdminsMessage into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.disable_domain_creation is not None:
            body["disable_domain_creation"] = self.disable_domain_creation
        if self.disable_gov_tag_creation is not None:
            body["disable_gov_tag_creation"] = self.disable_gov_tag_creation
        if self.status is not None:
            body["status"] = self.status
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> RestrictWorkspaceAdminsMessage:
        """Deserializes the RestrictWorkspaceAdminsMessage from a dictionary."""
        return cls(
            disable_domain_creation=d.get("disable_domain_creation", None),
            disable_gov_tag_creation=d.get("disable_gov_tag_creation", None),
            status=_enum(d, "status", RestrictWorkspaceAdminsMessageStatus),
        )


class RestrictWorkspaceAdminsMessageStatus(Enum):
    ALLOW_ALL = "ALLOW_ALL"
    RESTRICT_TOKENS_AND_JOB_RUN_AS = "RESTRICT_TOKENS_AND_JOB_RUN_AS"


@dataclass
class Setting:
    """A setting and its value at the workspace or account scope. Each setting has one value type, so
    one value field applies to it: a primitive wrapper (boolean_val, string_val or integer_val) or a
    setting-specific message. The settings metadata endpoint reports the field each setting uses.
    When updating a setting, set only the value field that matches its type. Responses return that
    field with the value configured at this scope, if one is set, together with the matching
    effective_* field, which holds the value in effect after Databricks applies account policies and
    defaults."""

    aibi_dashboard_embedding_access_policy: Optional[AibiDashboardEmbeddingAccessPolicy] = None
    """Setting value for aibi_dashboard_embedding_access_policy setting. This is the setting value set
    by consumers, check effective_aibi_dashboard_embedding_access_policy for final setting value."""

    aibi_dashboard_embedding_approved_domains: Optional[AibiDashboardEmbeddingApprovedDomains] = None
    """Setting value for aibi_dashboard_embedding_approved_domains setting. This is the setting value
    set by consumers, check effective_aibi_dashboard_embedding_approved_domains for final setting
    value."""

    allowed_apps_user_api_scopes: Optional[AllowedAppsUserApiScopesMessage] = None
    """Setting value for allowed_apps_user_api_scopes setting. This is the setting value set by
    consumers, check effective_allowed_apps_user_api_scopes for final setting value."""

    automatic_cluster_update_workspace: Optional[ClusterAutoRestartMessage] = None
    """Setting value for automatic_cluster_update_workspace setting. This is the setting value set by
    consumers, check effective_automatic_cluster_update_workspace for final setting value."""

    boolean_val: Optional[BooleanMessage] = None
    """Setting value for boolean type setting. This is the setting value set by consumers, check
    effective_boolean_val for final setting value."""

    collaboration_platform_connectivity: Optional[CollaborationPlatformConnectivityMessage] = None
    """Setting value for collaboration_platform_connectivity setting. This is the setting value set by
    consumers, check effective_collaboration_platform_connectivity for final setting value."""

    effective_aibi_dashboard_embedding_access_policy: Optional[AibiDashboardEmbeddingAccessPolicy] = None
    """Effective setting value for aibi_dashboard_embedding_access_policy setting. This is the final
    effective value of setting. To set a value use aibi_dashboard_embedding_access_policy."""

    effective_aibi_dashboard_embedding_approved_domains: Optional[AibiDashboardEmbeddingApprovedDomains] = None
    """Effective setting value for aibi_dashboard_embedding_approved_domains setting. This is the final
    effective value of setting. To set a value use aibi_dashboard_embedding_approved_domains."""

    effective_allowed_apps_user_api_scopes: Optional[AllowedAppsUserApiScopesMessage] = None
    """Effective setting value for allowed_apps_user_api_scopes setting. This is the final effective
    value of setting. To set a value use allowed_apps_user_api_scopes."""

    effective_automatic_cluster_update_workspace: Optional[ClusterAutoRestartMessage] = None
    """Effective setting value for automatic_cluster_update_workspace setting. This is the final
    effective value of setting. To set a value use automatic_cluster_update_workspace."""

    effective_boolean_val: Optional[BooleanMessage] = None
    """Effective setting value for boolean type setting. This is the final effective value of setting.
    To set a value use boolean_val."""

    effective_collaboration_platform_connectivity: Optional[CollaborationPlatformConnectivityMessage] = None
    """Effective setting value for collaboration_platform_connectivity setting. This is the final
    effective value of setting. To set a value use collaboration_platform_connectivity."""

    effective_integer_val: Optional[IntegerMessage] = None
    """Effective setting value for integer type setting. This is the final effective value of setting.
    To set a value use integer_val."""

    effective_operational_email_custom_recipient: Optional[OperationalEmailCustomRecipientMessage] = None
    """Effective setting value for operational_email_custom_recipient setting. This is the final
    effective value of setting. To set a value use operational_email_custom_recipient."""

    effective_personal_compute: Optional[PersonalComputeMessage] = None
    """Effective setting value for personal_compute setting. This is the final effective value of
    setting. To set a value use personal_compute."""

    effective_repo_allowlist_permission: Optional[ReposAllowListPermissionMessage] = None
    """Evaluated Git folder allowlist permission. To set a value, use repo_allowlist_permission."""

    effective_restrict_workspace_admins: Optional[RestrictWorkspaceAdminsMessage] = None
    """Effective setting value for restrict_workspace_admins setting. This is the final effective value
    of setting. To set a value use restrict_workspace_admins."""

    effective_string_val: Optional[StringMessage] = None
    """Effective setting value for string type setting. This is the final effective value of setting.
    To set a value use string_val."""

    effective_workspace_dashboard_theme: Optional[DashboardTheme] = None
    """Effective setting value for the workspace_dashboard_theme setting. This is the final effective
    value of the setting. To set a value, use workspace_dashboard_theme."""

    effective_workspace_label: Optional[WorkspaceLabelMessage] = None
    """Effective setting value for workspace_label setting. This is the final effective value of
    setting. To set a value use workspace_label."""

    integer_val: Optional[IntegerMessage] = None
    """Setting value for integer type setting. This is the setting value set by consumers, check
    effective_integer_val for final setting value."""

    name: Optional[str] = None
    """Name of the setting. The settings metadata endpoint lists the names available at each scope."""

    operational_email_custom_recipient: Optional[OperationalEmailCustomRecipientMessage] = None
    """Setting value for operational_email_custom_recipient setting. This is the setting value set by
    consumers, check effective_operational_email_custom_recipient for final setting value."""

    personal_compute: Optional[PersonalComputeMessage] = None
    """Setting value for personal_compute setting. This is the setting value set by consumers, check
    effective_personal_compute for final setting value."""

    repo_allowlist_permission: Optional[ReposAllowListPermissionMessage] = None
    """Saved Git folder allowlist permission. Check effective_repo_allowlist_permission for the
    evaluated value."""

    restrict_workspace_admins: Optional[RestrictWorkspaceAdminsMessage] = None
    """Setting value for restrict_workspace_admins setting. This is the setting value set by consumers,
    check effective_restrict_workspace_admins for final setting value."""

    string_val: Optional[StringMessage] = None
    """Setting value for string type setting. This is the setting value set by consumers, check
    effective_string_val for final setting value."""

    workspace_dashboard_theme: Optional[DashboardTheme] = None
    """Setting value for the workspace_dashboard_theme setting. This is the setting value set by
    consumers. Check effective_workspace_dashboard_theme for the final setting value."""

    workspace_label: Optional[WorkspaceLabelMessage] = None
    """Setting value for workspace_label setting. This is the setting value set by consumers, check
    effective_workspace_label for final setting value."""

    def as_dict(self) -> dict:
        """Serializes the Setting into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.aibi_dashboard_embedding_access_policy:
            body["aibi_dashboard_embedding_access_policy"] = self.aibi_dashboard_embedding_access_policy.as_dict()
        if self.aibi_dashboard_embedding_approved_domains:
            body["aibi_dashboard_embedding_approved_domains"] = self.aibi_dashboard_embedding_approved_domains.as_dict()
        if self.allowed_apps_user_api_scopes:
            body["allowed_apps_user_api_scopes"] = self.allowed_apps_user_api_scopes.as_dict()
        if self.automatic_cluster_update_workspace:
            body["automatic_cluster_update_workspace"] = self.automatic_cluster_update_workspace.as_dict()
        if self.boolean_val:
            body["boolean_val"] = self.boolean_val.as_dict()
        if self.collaboration_platform_connectivity:
            body["collaboration_platform_connectivity"] = self.collaboration_platform_connectivity.as_dict()
        if self.effective_aibi_dashboard_embedding_access_policy:
            body["effective_aibi_dashboard_embedding_access_policy"] = (
                self.effective_aibi_dashboard_embedding_access_policy.as_dict()
            )
        if self.effective_aibi_dashboard_embedding_approved_domains:
            body["effective_aibi_dashboard_embedding_approved_domains"] = (
                self.effective_aibi_dashboard_embedding_approved_domains.as_dict()
            )
        if self.effective_allowed_apps_user_api_scopes:
            body["effective_allowed_apps_user_api_scopes"] = self.effective_allowed_apps_user_api_scopes.as_dict()
        if self.effective_automatic_cluster_update_workspace:
            body["effective_automatic_cluster_update_workspace"] = (
                self.effective_automatic_cluster_update_workspace.as_dict()
            )
        if self.effective_boolean_val:
            body["effective_boolean_val"] = self.effective_boolean_val.as_dict()
        if self.effective_collaboration_platform_connectivity:
            body["effective_collaboration_platform_connectivity"] = (
                self.effective_collaboration_platform_connectivity.as_dict()
            )
        if self.effective_integer_val:
            body["effective_integer_val"] = self.effective_integer_val.as_dict()
        if self.effective_operational_email_custom_recipient:
            body["effective_operational_email_custom_recipient"] = (
                self.effective_operational_email_custom_recipient.as_dict()
            )
        if self.effective_personal_compute:
            body["effective_personal_compute"] = self.effective_personal_compute.as_dict()
        if self.effective_repo_allowlist_permission:
            body["effective_repo_allowlist_permission"] = self.effective_repo_allowlist_permission.as_dict()
        if self.effective_restrict_workspace_admins:
            body["effective_restrict_workspace_admins"] = self.effective_restrict_workspace_admins.as_dict()
        if self.effective_string_val:
            body["effective_string_val"] = self.effective_string_val.as_dict()
        if self.effective_workspace_dashboard_theme:
            body["effective_workspace_dashboard_theme"] = self.effective_workspace_dashboard_theme.as_dict()
        if self.effective_workspace_label:
            body["effective_workspace_label"] = self.effective_workspace_label.as_dict()
        if self.integer_val:
            body["integer_val"] = self.integer_val.as_dict()
        if self.name is not None:
            body["name"] = self.name
        if self.operational_email_custom_recipient:
            body["operational_email_custom_recipient"] = self.operational_email_custom_recipient.as_dict()
        if self.personal_compute:
            body["personal_compute"] = self.personal_compute.as_dict()
        if self.repo_allowlist_permission:
            body["repo_allowlist_permission"] = self.repo_allowlist_permission.as_dict()
        if self.restrict_workspace_admins:
            body["restrict_workspace_admins"] = self.restrict_workspace_admins.as_dict()
        if self.string_val:
            body["string_val"] = self.string_val.as_dict()
        if self.workspace_dashboard_theme:
            body["workspace_dashboard_theme"] = self.workspace_dashboard_theme.as_dict()
        if self.workspace_label:
            body["workspace_label"] = self.workspace_label.as_dict()
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the Setting into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.aibi_dashboard_embedding_access_policy:
            body["aibi_dashboard_embedding_access_policy"] = self.aibi_dashboard_embedding_access_policy
        if self.aibi_dashboard_embedding_approved_domains:
            body["aibi_dashboard_embedding_approved_domains"] = self.aibi_dashboard_embedding_approved_domains
        if self.allowed_apps_user_api_scopes:
            body["allowed_apps_user_api_scopes"] = self.allowed_apps_user_api_scopes
        if self.automatic_cluster_update_workspace:
            body["automatic_cluster_update_workspace"] = self.automatic_cluster_update_workspace
        if self.boolean_val:
            body["boolean_val"] = self.boolean_val
        if self.collaboration_platform_connectivity:
            body["collaboration_platform_connectivity"] = self.collaboration_platform_connectivity
        if self.effective_aibi_dashboard_embedding_access_policy:
            body["effective_aibi_dashboard_embedding_access_policy"] = (
                self.effective_aibi_dashboard_embedding_access_policy
            )
        if self.effective_aibi_dashboard_embedding_approved_domains:
            body["effective_aibi_dashboard_embedding_approved_domains"] = (
                self.effective_aibi_dashboard_embedding_approved_domains
            )
        if self.effective_allowed_apps_user_api_scopes:
            body["effective_allowed_apps_user_api_scopes"] = self.effective_allowed_apps_user_api_scopes
        if self.effective_automatic_cluster_update_workspace:
            body["effective_automatic_cluster_update_workspace"] = self.effective_automatic_cluster_update_workspace
        if self.effective_boolean_val:
            body["effective_boolean_val"] = self.effective_boolean_val
        if self.effective_collaboration_platform_connectivity:
            body["effective_collaboration_platform_connectivity"] = self.effective_collaboration_platform_connectivity
        if self.effective_integer_val:
            body["effective_integer_val"] = self.effective_integer_val
        if self.effective_operational_email_custom_recipient:
            body["effective_operational_email_custom_recipient"] = self.effective_operational_email_custom_recipient
        if self.effective_personal_compute:
            body["effective_personal_compute"] = self.effective_personal_compute
        if self.effective_repo_allowlist_permission:
            body["effective_repo_allowlist_permission"] = self.effective_repo_allowlist_permission
        if self.effective_restrict_workspace_admins:
            body["effective_restrict_workspace_admins"] = self.effective_restrict_workspace_admins
        if self.effective_string_val:
            body["effective_string_val"] = self.effective_string_val
        if self.effective_workspace_dashboard_theme:
            body["effective_workspace_dashboard_theme"] = self.effective_workspace_dashboard_theme
        if self.effective_workspace_label:
            body["effective_workspace_label"] = self.effective_workspace_label
        if self.integer_val:
            body["integer_val"] = self.integer_val
        if self.name is not None:
            body["name"] = self.name
        if self.operational_email_custom_recipient:
            body["operational_email_custom_recipient"] = self.operational_email_custom_recipient
        if self.personal_compute:
            body["personal_compute"] = self.personal_compute
        if self.repo_allowlist_permission:
            body["repo_allowlist_permission"] = self.repo_allowlist_permission
        if self.restrict_workspace_admins:
            body["restrict_workspace_admins"] = self.restrict_workspace_admins
        if self.string_val:
            body["string_val"] = self.string_val
        if self.workspace_dashboard_theme:
            body["workspace_dashboard_theme"] = self.workspace_dashboard_theme
        if self.workspace_label:
            body["workspace_label"] = self.workspace_label
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> Setting:
        """Deserializes the Setting from a dictionary."""
        return cls(
            aibi_dashboard_embedding_access_policy=_from_dict(
                d, "aibi_dashboard_embedding_access_policy", AibiDashboardEmbeddingAccessPolicy
            ),
            aibi_dashboard_embedding_approved_domains=_from_dict(
                d, "aibi_dashboard_embedding_approved_domains", AibiDashboardEmbeddingApprovedDomains
            ),
            allowed_apps_user_api_scopes=_from_dict(d, "allowed_apps_user_api_scopes", AllowedAppsUserApiScopesMessage),
            automatic_cluster_update_workspace=_from_dict(
                d, "automatic_cluster_update_workspace", ClusterAutoRestartMessage
            ),
            boolean_val=_from_dict(d, "boolean_val", BooleanMessage),
            collaboration_platform_connectivity=_from_dict(
                d, "collaboration_platform_connectivity", CollaborationPlatformConnectivityMessage
            ),
            effective_aibi_dashboard_embedding_access_policy=_from_dict(
                d, "effective_aibi_dashboard_embedding_access_policy", AibiDashboardEmbeddingAccessPolicy
            ),
            effective_aibi_dashboard_embedding_approved_domains=_from_dict(
                d, "effective_aibi_dashboard_embedding_approved_domains", AibiDashboardEmbeddingApprovedDomains
            ),
            effective_allowed_apps_user_api_scopes=_from_dict(
                d, "effective_allowed_apps_user_api_scopes", AllowedAppsUserApiScopesMessage
            ),
            effective_automatic_cluster_update_workspace=_from_dict(
                d, "effective_automatic_cluster_update_workspace", ClusterAutoRestartMessage
            ),
            effective_boolean_val=_from_dict(d, "effective_boolean_val", BooleanMessage),
            effective_collaboration_platform_connectivity=_from_dict(
                d, "effective_collaboration_platform_connectivity", CollaborationPlatformConnectivityMessage
            ),
            effective_integer_val=_from_dict(d, "effective_integer_val", IntegerMessage),
            effective_operational_email_custom_recipient=_from_dict(
                d, "effective_operational_email_custom_recipient", OperationalEmailCustomRecipientMessage
            ),
            effective_personal_compute=_from_dict(d, "effective_personal_compute", PersonalComputeMessage),
            effective_repo_allowlist_permission=_from_dict(
                d, "effective_repo_allowlist_permission", ReposAllowListPermissionMessage
            ),
            effective_restrict_workspace_admins=_from_dict(
                d, "effective_restrict_workspace_admins", RestrictWorkspaceAdminsMessage
            ),
            effective_string_val=_from_dict(d, "effective_string_val", StringMessage),
            effective_workspace_dashboard_theme=_from_dict(d, "effective_workspace_dashboard_theme", DashboardTheme),
            effective_workspace_label=_from_dict(d, "effective_workspace_label", WorkspaceLabelMessage),
            integer_val=_from_dict(d, "integer_val", IntegerMessage),
            name=d.get("name", None),
            operational_email_custom_recipient=_from_dict(
                d, "operational_email_custom_recipient", OperationalEmailCustomRecipientMessage
            ),
            personal_compute=_from_dict(d, "personal_compute", PersonalComputeMessage),
            repo_allowlist_permission=_from_dict(d, "repo_allowlist_permission", ReposAllowListPermissionMessage),
            restrict_workspace_admins=_from_dict(d, "restrict_workspace_admins", RestrictWorkspaceAdminsMessage),
            string_val=_from_dict(d, "string_val", StringMessage),
            workspace_dashboard_theme=_from_dict(d, "workspace_dashboard_theme", DashboardTheme),
            workspace_label=_from_dict(d, "workspace_label", WorkspaceLabelMessage),
        )


@dataclass
class SettingsMetadata:
    description: Optional[str] = None
    """Setting description for what this setting controls"""

    display_name: Optional[str] = None
    """Human-readable display name for the setting or feature preview. This field may be unset if no
    display name is available."""

    docs_link: Optional[str] = None
    """Link to databricks documentation for the setting"""

    name: Optional[str] = None
    """Name of the setting."""

    preview_phase: Optional[PreviewPhase] = None
    """Preview phase for feature preview settings. This field is not set for non-preview settings."""

    type: Optional[str] = None
    """Sample message depicting the type of the setting. To set this setting, the value sent must match
    this type."""

    def as_dict(self) -> dict:
        """Serializes the SettingsMetadata into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.description is not None:
            body["description"] = self.description
        if self.display_name is not None:
            body["display_name"] = self.display_name
        if self.docs_link is not None:
            body["docs_link"] = self.docs_link
        if self.name is not None:
            body["name"] = self.name
        if self.preview_phase is not None:
            body["preview_phase"] = self.preview_phase.value
        if self.type is not None:
            body["type"] = self.type
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the SettingsMetadata into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.description is not None:
            body["description"] = self.description
        if self.display_name is not None:
            body["display_name"] = self.display_name
        if self.docs_link is not None:
            body["docs_link"] = self.docs_link
        if self.name is not None:
            body["name"] = self.name
        if self.preview_phase is not None:
            body["preview_phase"] = self.preview_phase
        if self.type is not None:
            body["type"] = self.type
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> SettingsMetadata:
        """Deserializes the SettingsMetadata from a dictionary."""
        return cls(
            description=d.get("description", None),
            display_name=d.get("display_name", None),
            docs_link=d.get("docs_link", None),
            name=d.get("name", None),
            preview_phase=_enum(d, "preview_phase", PreviewPhase),
            type=d.get("type", None),
        )


@dataclass
class StringMessage:
    value: Optional[str] = None
    """Represents a generic string value."""

    def as_dict(self) -> dict:
        """Serializes the StringMessage into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.value is not None:
            body["value"] = self.value
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the StringMessage into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.value is not None:
            body["value"] = self.value
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> StringMessage:
        """Deserializes the StringMessage from a dictionary."""
        return cls(value=d.get("value", None))


@dataclass
class UserPreference:
    """User Preference represents a user-specific setting scoped to an individual user within an
    account. Unlike workspace or account settings that apply to all users, user preferences allow
    personal customization (e.g., UI theme, editor preferences) without affecting other users."""

    boolean_val: Optional[BooleanMessage] = None
    """Holds the value that the user set for a boolean preference. Each preference uses either
    ``boolean_val`` or ``string_val``, depending on its type. Responses omit the user-set value when
    the user has not set one."""

    effective_boolean_val: Optional[BooleanMessage] = None
    """Holds the value that takes effect for a boolean preference. The server evaluates it from the
    user-set value and the preference's policy, so it can differ from ``boolean_val``. When the user
    has not set a value, it reflects the preference's default."""

    effective_string_val: Optional[StringMessage] = None
    """Holds the value that takes effect for a string preference, as evaluated by the server."""

    name: Optional[str] = None
    """Identifies the user preference. The "List user preferences and their metadata" method returns
    the valid names."""

    string_val: Optional[StringMessage] = None
    """Holds the value that the user set for a string preference."""

    user_id: Optional[str] = None
    """Identifies the user that the preference belongs to. The value is the numeric account user ID
    that the Account Users API (https://docs.databricks.com/api/account/accountusersv2/list)
    returns."""

    def as_dict(self) -> dict:
        """Serializes the UserPreference into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.boolean_val:
            body["boolean_val"] = self.boolean_val.as_dict()
        if self.effective_boolean_val:
            body["effective_boolean_val"] = self.effective_boolean_val.as_dict()
        if self.effective_string_val:
            body["effective_string_val"] = self.effective_string_val.as_dict()
        if self.name is not None:
            body["name"] = self.name
        if self.string_val:
            body["string_val"] = self.string_val.as_dict()
        if self.user_id is not None:
            body["user_id"] = self.user_id
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the UserPreference into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.boolean_val:
            body["boolean_val"] = self.boolean_val
        if self.effective_boolean_val:
            body["effective_boolean_val"] = self.effective_boolean_val
        if self.effective_string_val:
            body["effective_string_val"] = self.effective_string_val
        if self.name is not None:
            body["name"] = self.name
        if self.string_val:
            body["string_val"] = self.string_val
        if self.user_id is not None:
            body["user_id"] = self.user_id
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> UserPreference:
        """Deserializes the UserPreference from a dictionary."""
        return cls(
            boolean_val=_from_dict(d, "boolean_val", BooleanMessage),
            effective_boolean_val=_from_dict(d, "effective_boolean_val", BooleanMessage),
            effective_string_val=_from_dict(d, "effective_string_val", StringMessage),
            name=d.get("name", None),
            string_val=_from_dict(d, "string_val", StringMessage),
            user_id=d.get("user_id", None),
        )


@dataclass
class WorkspaceLabelMessage:
    """Workspace label and color for display (e.g. in account console)."""

    color: Optional[str] = None
    """Color of the label badge. The supported colors are coral, lemon, lime, turquoise, indigo, purple
    and pink. It is an empty string when no label is set."""

    label: Optional[str] = None
    """Text of the label shown next to the workspace name in the top navigation bar. An empty string
    means no label is set."""

    def as_dict(self) -> dict:
        """Serializes the WorkspaceLabelMessage into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.color is not None:
            body["color"] = self.color
        if self.label is not None:
            body["label"] = self.label
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the WorkspaceLabelMessage into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.color is not None:
            body["color"] = self.color
        if self.label is not None:
            body["label"] = self.label
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> WorkspaceLabelMessage:
        """Deserializes the WorkspaceLabelMessage from a dictionary."""
        return cls(color=d.get("color", None), label=d.get("label", None))


class AccountSettingsV2API:
    """APIs to manage account level settings"""

    def __init__(self, api_client):
        self._api = api_client

    def get_public_account_setting(self, name: str) -> Setting:
        """Get a setting value at account level. See :method:settingsv2/listaccountsettingsmetadata for list of
        setting available via public APIs at account level.

        :param name: str

        :returns: :class:`Setting`
        """

        headers = {
            "Accept": "application/json",
        }

        res = self._api.do("GET", f"/api/2.1/accounts/{self._api.account_id}/settings/{name}", headers=headers)
        return Setting.from_dict(res)

    def get_public_account_user_preference(self, user_id: str, name: str) -> UserPreference:
        """Get a user preference for a specific user. User preferences are personal settings that allow
        individual customization without affecting other users. See
        :method:settingsv2/listaccountuserpreferencesmetadata for list of user preferences available via
        public APIs.

        :param user_id: str
          User ID of the user whose setting is being retrieved.
        :param name: str
          Identifies the user preference to retrieve.

        :returns: :class:`UserPreference`
        """

        headers = {
            "Accept": "application/json",
        }

        res = self._api.do(
            "GET", f"/api/2.1/accounts/{self._api.account_id}/users/{user_id}/settings/{name}", headers=headers
        )
        return UserPreference.from_dict(res)

    def list_account_settings_metadata(
        self, *, page_size: Optional[int] = None, page_token: Optional[str] = None
    ) -> Iterator[SettingsMetadata]:
        """List valid setting keys and metadata. These settings are available to be referenced via GET
        :method:settingsv2/getpublicaccountsetting and PATCH :method:settingsv2/patchpublicaccountsetting APIs

        :param page_size: int (optional)
          The maximum number of settings to return. The service may return fewer than this value. If
          unspecified, at most 200 settings will be returned. The maximum value is 1000; values above 1000
          will be coerced to 1000.
        :param page_token: str (optional)
          A page token, received from a previous ``ListAccountSettingsMetadataRequest`` call. Provide this to
          retrieve the subsequent page.

          When paginating, all other parameters provided to ``ListAccountSettingsMetadataRequest`` must match
          the call that provided the page token.

        :returns: Iterator over :class:`SettingsMetadata`
        """

        query = {}
        if page_size is not None:
            query["page_size"] = page_size
        if page_token is not None:
            query["page_token"] = page_token
        headers = {
            "Accept": "application/json",
        }

        while True:
            json = self._api.do(
                "GET", f"/api/2.1/accounts/{self._api.account_id}/settings-metadata", query=query, headers=headers
            )
            if "settings_metadata" in json:
                for v in json["settings_metadata"]:
                    yield SettingsMetadata.from_dict(v)
            if "next_page_token" not in json or not json["next_page_token"]:
                return
            query["page_token"] = json["next_page_token"]

    def list_account_user_preferences_metadata(
        self, user_id: str, *, page_size: Optional[int] = None, page_token: Optional[str] = None
    ) -> Iterator[SettingsMetadata]:
        """List valid user preferences and their metadata for a specific user. User preferences are personal
        settings that allow individual customization without affecting other users. These settings are
        available to be referenced via GET :method:settingsv2/getpublicaccountuserpreference and PATCH
        :method:settingsv2/patchpublicaccountuserpreference APIs

        :param user_id: str
          User ID of the user whose settings metadata is being retrieved.
        :param page_size: int (optional)
          The maximum number of settings to return. The service may return fewer than this value. If
          unspecified, at most 200 settings will be returned. The maximum value is 1000; values above 1000
          will be coerced to 1000.
        :param page_token: str (optional)
          A page token, received from a previous ``ListAccountUserPreferencesMetadataRequest`` call. Provide
          this to retrieve the subsequent page.

          When paginating, all other parameters provided to ``ListAccountUserPreferencesMetadataRequest`` must
          match the call that provided the page token.

        :returns: Iterator over :class:`SettingsMetadata`
        """

        query = {}
        if page_size is not None:
            query["page_size"] = page_size
        if page_token is not None:
            query["page_token"] = page_token
        headers = {
            "Accept": "application/json",
        }

        while True:
            json = self._api.do(
                "GET",
                f"/api/2.1/accounts/{self._api.account_id}/users/{user_id}/settings-metadata",
                query=query,
                headers=headers,
            )
            if "settings_metadata" in json:
                for v in json["settings_metadata"]:
                    yield SettingsMetadata.from_dict(v)
            if "next_page_token" not in json or not json["next_page_token"]:
                return
            query["page_token"] = json["next_page_token"]

    def patch_public_account_setting(self, name: str, setting: Setting) -> Setting:
        """Patch a setting value at account level. See :method:settingsv2/listaccountsettingsmetadata for list of
        setting available via public APIs at account level. To determine the correct field to include in a
        patch request, refer to the type field of the setting returned in the
        :method:settingsv2/listaccountsettingsmetadata response.

        Note: Page refresh is required for changes to take effect in UI.

        :param name: str
        :param setting: :class:`Setting`

        :returns: :class:`Setting`
        """

        body = setting.as_dict()
        query = {}
        headers = {
            "Accept": "application/json",
            "Content-Type": "application/json",
        }

        res = self._api.do(
            "PATCH", f"/api/2.1/accounts/{self._api.account_id}/settings/{name}", body=body, headers=headers
        )
        return Setting.from_dict(res)

    def patch_public_account_user_preference(self, user_id: str, name: str, setting: UserPreference) -> UserPreference:
        """Update a user preference for a specific user. User preferences are personal settings that allow
        individual customization without affecting other users. See
        :method:settingsv2/listaccountuserpreferencesmetadata for list of user preferences available via
        public APIs.

        Note: Page refresh is required for changes to take effect in UI.

        :param user_id: str
          User ID of the user whose setting is being updated.
        :param name: str
          Identifies the user preference to update. The request body's ``name`` and ``user_id`` are ignored;
          the path parameters select the preference.
        :param setting: :class:`UserPreference`

        :returns: :class:`UserPreference`
        """

        body = setting.as_dict()
        query = {}
        headers = {
            "Accept": "application/json",
            "Content-Type": "application/json",
        }

        res = self._api.do(
            "PATCH",
            f"/api/2.1/accounts/{self._api.account_id}/users/{user_id}/settings/{name}",
            body=body,
            headers=headers,
        )
        return UserPreference.from_dict(res)


class WorkspaceSettingsV2API:
    """APIs to manage workspace level settings"""

    def __init__(self, api_client):
        self._api = api_client

    def get_public_workspace_setting(self, name: str) -> Setting:
        """Get a setting value at workspace level. See :method:settingsv2/listworkspacesettingsmetadata for the
        list of settings available via public APIs.

        :param name: str
          Name of the setting to retrieve.

        :returns: :class:`Setting`
        """

        headers = {
            "Accept": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        res = self._api.do("GET", f"/api/2.1/settings/{name}", headers=headers)
        return Setting.from_dict(res)

    def list_workspace_settings_metadata(
        self, *, page_size: Optional[int] = None, page_token: Optional[str] = None
    ) -> Iterator[SettingsMetadata]:
        """List valid setting keys and metadata. These settings are available to be referenced via GET
        :method:settingsv2/getpublicworkspacesetting and PATCH :method:settingsv2/patchpublicworkspacesetting
        APIs

        :param page_size: int (optional)
          The maximum number of settings to return. The service may return fewer than this value. If
          unspecified, at most 200 settings will be returned. The maximum value is 1000; values above 1000
          will be coerced to 1000.
        :param page_token: str (optional)
          A page token, received from a previous ``ListWorkspaceSettingsMetadataRequest`` call. Provide this
          to retrieve the subsequent page.

          When paginating, all other parameters provided to ``ListWorkspaceSettingsMetadataRequest`` must
          match the call that provided the page token.

        :returns: Iterator over :class:`SettingsMetadata`
        """

        query = {}
        if page_size is not None:
            query["page_size"] = page_size
        if page_token is not None:
            query["page_token"] = page_token
        headers = {
            "Accept": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        while True:
            json = self._api.do("GET", "/api/2.1/settings-metadata", query=query, headers=headers)
            if "settings_metadata" in json:
                for v in json["settings_metadata"]:
                    yield SettingsMetadata.from_dict(v)
            if "next_page_token" not in json or not json["next_page_token"]:
                return
            query["page_token"] = json["next_page_token"]

    def patch_public_workspace_setting(self, name: str, setting: Setting) -> Setting:
        """Patch a setting value at workspace level. See :method:settingsv2/listworkspacesettingsmetadata for the
        list of settings available via public APIs at workspace level. To determine the correct field to
        include in a patch request, refer to the type field of the setting returned in the
        :method:settingsv2/listworkspacesettingsmetadata response.

        Note: Page refresh is required for changes to take effect in UI.

        :param name: str
          Name of the setting to update.
        :param setting: :class:`Setting`

        :returns: :class:`Setting`
        """

        body = setting.as_dict()
        query = {}
        headers = {
            "Accept": "application/json",
            "Content-Type": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        res = self._api.do("PATCH", f"/api/2.1/settings/{name}", body=body, headers=headers)
        return Setting.from_dict(res)
