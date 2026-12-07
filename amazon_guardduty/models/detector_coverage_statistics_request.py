from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .coverage_filter_criteria import CoverageFilterCriteria, CoverageFilterCriteriaDict
from .enums.statistics_type import StatisticsTypeOrStr


class DetectorCoverageStatisticsRequest(SdkBaseModel):
    filter_criteria: Optional[CoverageFilterCriteria] = Field(default=UNSET, alias="FilterCriteria")
    statistics_type: list[StatisticsTypeOrStr] = Field(alias="StatisticsType")
    """Represents the statistics type used to aggregate the coverage details."""


class DetectorCoverageStatisticsRequestDict(TypedDict):
    filter_criteria: NotRequired[CoverageFilterCriteriaDict]
    statistics_type: list[StatisticsTypeOrStr]
