from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .coverage_statistics import CoverageStatistics, CoverageStatisticsDict


class GetCoverageStatisticsResponse(SdkBaseModel):
    coverage_statistics: Optional[CoverageStatistics] = Field(default=UNSET, alias="CoverageStatistics")


class GetCoverageStatisticsResponseDict(TypedDict):
    coverage_statistics: NotRequired[CoverageStatisticsDict]
