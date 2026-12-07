from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .finding_statistics import FindingStatistics, FindingStatisticsDict


class GetFindingsStatisticsResponse(SdkBaseModel):
    finding_statistics: FindingStatistics = Field(alias="FindingStatistics")
    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The pagination parameter to be used on the next list operation to retrieve more items. This parameter is
    currently not supported."""


class GetFindingsStatisticsResponseDict(TypedDict):
    finding_statistics: FindingStatisticsDict
    next_token: NotRequired[str]
