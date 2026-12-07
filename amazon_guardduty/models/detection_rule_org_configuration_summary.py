from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.mode_detection_rule_org_configuration_summary import ModeDetectionRuleOrgConfigurationSummaryOrStr
from .enums.status_detection_rule_org_configuration_summary import StatusDetectionRuleOrgConfigurationSummaryOrStr


class DetectionRuleOrgConfigurationSummary(SdkBaseModel):
    rule_id: str = Field(alias="RuleId")
    """The unique identifier for the custom detection rule."""

    mode: ModeDetectionRuleOrgConfigurationSummaryOrStr = Field(alias="Mode")
    """The rule execution mode."""

    status: StatusDetectionRuleOrgConfigurationSummaryOrStr = Field(alias="Status")
    """The configuration status."""

    status_reason: Optional[str] = Field(default=UNSET, alias="StatusReason")
    """The reason for the current configuration status."""

    created_at: RFC3339DateTime = Field(alias="CreatedAt")
    """The timestamp when the organization configuration was created."""

    updated_at: RFC3339DateTime = Field(alias="UpdatedAt")
    """The timestamp when the organization configuration was last updated."""

    expires_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="ExpiresAt")
    """The timestamp when the organization configuration expires."""


class DetectionRuleOrgConfigurationSummaryDict(TypedDict):
    rule_id: str
    mode: ModeDetectionRuleOrgConfigurationSummaryOrStr
    status: StatusDetectionRuleOrgConfigurationSummaryOrStr
    status_reason: NotRequired[str]
    created_at: RFC3339DateTime
    updated_at: RFC3339DateTime
    expires_at: NotRequired[RFC3339DateTime]
