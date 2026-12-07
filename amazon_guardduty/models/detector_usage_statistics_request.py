from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.usage_statistic_type import UsageStatisticTypeOrStr
from .usage_criteria import UsageCriteria, UsageCriteriaDict


class DetectorUsageStatisticsRequest(SdkBaseModel):
    usage_statistic_type: UsageStatisticTypeOrStr = Field(alias="UsageStatisticType")
    """The type of usage statistics to retrieve."""

    usage_criteria: UsageCriteria = Field(alias="UsageCriteria")
    unit: Optional[str] = Field(default=UNSET, alias="Unit")
    """The currency unit you would like to view your usage statistics in. Current valid values are USD."""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The maximum number of results to return in the response."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """A token to use for paginating results that are returned in the response. Set the value of this parameter to null
    for the first request to a list action. For subsequent calls, use the NextToken value returned from the previous
    request to continue listing results after the first page."""


class DetectorUsageStatisticsRequestDict(TypedDict):
    usage_statistic_type: UsageStatisticTypeOrStr
    usage_criteria: UsageCriteriaDict
    unit: NotRequired[str]
    max_results: NotRequired[int]
    next_token: NotRequired[str]
