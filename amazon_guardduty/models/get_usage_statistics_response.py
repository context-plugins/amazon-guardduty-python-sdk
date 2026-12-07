from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .usage_statistics import UsageStatistics, UsageStatisticsDict


class GetUsageStatisticsResponse(SdkBaseModel):
    usage_statistics: Optional[UsageStatistics] = Field(default=UNSET, alias="UsageStatistics")
    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The pagination parameter to be used on the next list operation to retrieve more items."""


class GetUsageStatisticsResponseDict(TypedDict):
    usage_statistics: NotRequired[UsageStatisticsDict]
    next_token: NotRequired[str]
