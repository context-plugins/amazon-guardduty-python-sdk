from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .detection_rule_filter import DetectionRuleFilter, DetectionRuleFilterDict


class CustomDetectionRuleRuleRequest(SdkBaseModel):
    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The maximum number of results to return in a single page. Minimum value of 1, maximum value of 100."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """A pagination token from a previous response. Use this token to retrieve the next page of results."""

    filters: Optional[list[DetectionRuleFilter]] = Field(default=UNSET, alias="Filters")
    """A list of filter criteria to apply when listing custom detection rules."""


class CustomDetectionRuleRuleRequestDict(TypedDict):
    max_results: NotRequired[int]
    next_token: NotRequired[str]
    filters: NotRequired[list[DetectionRuleFilterDict]]
