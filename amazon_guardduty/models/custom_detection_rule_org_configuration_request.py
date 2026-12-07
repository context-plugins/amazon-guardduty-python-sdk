from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.mode_variant_iicjse import ModeVariantIicjseOrStr


class CustomDetectionRuleOrgConfigurationRequest(SdkBaseModel):
    rule_id: str = Field(alias="RuleId")
    """The unique identifier for the custom detection rule."""

    mode: ModeVariantIicjseOrStr = Field(alias="Mode")
    """The execution mode of the organization configuration. Valid values: LIVE | DRY_RUN."""

    include_account_ids: Optional[list[str]] = Field(default=UNSET, alias="IncludeAccountIds")
    """The account IDs to include in the organization configuration. Mutually exclusive with ExcludeAccountIds."""

    exclude_account_ids: Optional[list[str]] = Field(default=UNSET, alias="ExcludeAccountIds")
    """The account IDs to exclude from the organization configuration. Mutually exclusive with IncludeAccountIds."""

    client_token: Optional[str] = Field(default=UNSET, alias="ClientToken")
    """A unique, case-sensitive identifier to ensure that the operation completes no more than one time."""


class CustomDetectionRuleOrgConfigurationRequestDict(TypedDict):
    rule_id: str
    mode: ModeVariantIicjseOrStr
    include_account_ids: NotRequired[list[str]]
    exclude_account_ids: NotRequired[list[str]]
    client_token: NotRequired[str]
