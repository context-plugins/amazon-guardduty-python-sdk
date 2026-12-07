from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.finding_statistic_type import FindingStatisticTypeOrStr
from .enums.group_by import GroupByOrStr
from .enums.order_by_detector_findings_statistics_request import OrderByDetectorFindingsStatisticsRequestOrStr
from .finding_criteria import FindingCriteria, FindingCriteriaDict


class DetectorFindingsStatisticsRequest(SdkBaseModel):
    finding_statistic_types: Optional[list[FindingStatisticTypeOrStr]] = Field(
        default=UNSET, alias="FindingStatisticTypes"
    )
    """The types of finding statistics to retrieve."""

    finding_criteria: Optional[FindingCriteria] = Field(default=UNSET, alias="FindingCriteria")
    group_by: Optional[GroupByOrStr] = Field(default=UNSET, alias="GroupBy")
    """Displays the findings statistics grouped by one of the listed valid values."""

    order_by: Optional[OrderByDetectorFindingsStatisticsRequestOrStr] = Field(default=UNSET, alias="OrderBy")
    """Displays the sorted findings in the requested order. The default value of orderBy is DESC. You can use this
    parameter only with the groupBy parameter."""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The maximum number of results to be returned in the response. The default value is 25. You can use this parameter
    only with the groupBy parameter."""


class DetectorFindingsStatisticsRequestDict(TypedDict):
    finding_statistic_types: NotRequired[list[FindingStatisticTypeOrStr]]
    finding_criteria: NotRequired[FindingCriteriaDict]
    group_by: NotRequired[GroupByOrStr]
    order_by: NotRequired[OrderByDetectorFindingsStatisticsRequestOrStr]
    max_results: NotRequired[int]
