from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.condition import ConditionOrStr
from .enums.name_amazon_guard_duty_custom_detection_rule_api import NameAmazonGuardDutyCustomDetectionRuleApiOrStr


class DetectionRuleFilter(SdkBaseModel):
    name: NameAmazonGuardDutyCustomDetectionRuleApiOrStr = Field(alias="Name")
    """The name of the field to filter by."""

    values: list[str] = Field(alias="Values")
    """The values to match against the specified filter name."""

    condition: Optional[ConditionOrStr] = Field(default=UNSET, alias="Condition")
    """The condition to apply to the filter. For example, EQUALS or CONTAINS."""


class DetectionRuleFilterDict(TypedDict):
    name: NameAmazonGuardDutyCustomDetectionRuleApiOrStr
    values: list[str]
    condition: NotRequired[ConditionOrStr]
