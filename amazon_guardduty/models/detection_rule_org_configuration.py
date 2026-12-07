from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.mode_variant_iicjse import ModeVariantIicjseOrStr
from .enums.status import StatusOrStr


class DetectionRuleOrgConfiguration(SdkBaseModel):
    rule_id: str = Field(alias="RuleId")
    """The unique identifier for the custom detection rule."""

    mode: ModeVariantIicjseOrStr = Field(alias="Mode")
    """The execution mode of the organization configuration. Valid values: LIVE | DRY_RUN."""

    status: StatusOrStr = Field(alias="Status")
    """The configuration status. Valid values: ACTIVE | PROCESSING | FAILED."""

    status_reason: Optional[str] = Field(default=UNSET, alias="StatusReason")
    """The reason for the current configuration status."""

    include_account_ids: list[str] = Field(alias="IncludeAccountIds")
    """A list of member account IDs included in the organization configuration. Mutually exclusive with
    ExcludeAccountIds."""

    exclude_account_ids: list[str] = Field(alias="ExcludeAccountIds")
    """A list of member account IDs excluded from the organization configuration. Mutually exclusive with
    IncludeAccountIds."""

    created_at: RFC3339DateTime = Field(alias="CreatedAt")
    """The timestamp when the organization configuration was created."""

    updated_at: RFC3339DateTime = Field(alias="UpdatedAt")
    """The timestamp when the organization configuration was last updated."""

    expires_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="ExpiresAt")
    """The timestamp when the organization configuration expires."""


class DetectionRuleOrgConfigurationDict(TypedDict):
    rule_id: str
    mode: ModeVariantIicjseOrStr
    status: StatusOrStr
    status_reason: NotRequired[str]
    include_account_ids: list[str]
    exclude_account_ids: list[str]
    created_at: RFC3339DateTime
    updated_at: RFC3339DateTime
    expires_at: NotRequired[RFC3339DateTime]
