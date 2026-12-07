from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .rule_summary import RuleSummary, RuleSummaryDict


class ListCustomDetectionRulesResponse(SdkBaseModel):
    rules: list[RuleSummary] = Field(alias="Rules")
    """A list of custom detection rule summaries."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """A pagination token to retrieve the next page of results. If this field is empty, there are no additional
    results."""


class ListCustomDetectionRulesResponseDict(TypedDict):
    rules: list[RuleSummaryDict]
    next_token: NotRequired[str]
