from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.mode_variant_iicjse import ModeVariantIicjseOrStr


class CustomDetectionRuleOrgConfigurationRequestUpdateCustomDetectionRuleOrgConfiguration(SdkBaseModel):
    mode: ModeVariantIicjseOrStr = Field(alias="Mode")
    """The execution mode of the organization configuration. Valid values: LIVE | DRY_RUN."""

    include_account_ids: Optional[list[str]] = Field(default=UNSET, alias="IncludeAccountIds")
    """The account IDs to include in the organization configuration. Mutually exclusive with ExcludeAccountIds."""

    exclude_account_ids: Optional[list[str]] = Field(default=UNSET, alias="ExcludeAccountIds")
    """The account IDs to exclude from the organization configuration. Mutually exclusive with IncludeAccountIds."""


class CustomDetectionRuleOrgConfigurationRequestUpdateCustomDetectionRuleOrgConfigurationDict(TypedDict):
    mode: ModeVariantIicjseOrStr
    include_account_ids: NotRequired[list[str]]
    exclude_account_ids: NotRequired[list[str]]
