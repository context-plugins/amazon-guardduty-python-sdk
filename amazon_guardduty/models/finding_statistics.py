from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .account_statistics import AccountStatistics, AccountStatisticsDict
from .date_statistics import DateStatistics, DateStatisticsDict
from .finding_type_statistics import FindingTypeStatistics, FindingTypeStatisticsDict
from .resource_statistics import ResourceStatistics, ResourceStatisticsDict
from .severity_statistics import SeverityStatistics, SeverityStatisticsDict


class FindingStatistics(SdkBaseModel):
    count_by_severity: Optional[dict[str, int]] = Field(default=UNSET, alias="CountBySeverity")
    """Represents a list of map of severity to count statistics for a set of findings."""

    grouped_by_account: Optional[list[AccountStatistics]] = Field(default=UNSET, alias="GroupedByAccount")
    """Represents a list of map of accounts with a findings count associated with each account."""

    grouped_by_date: Optional[list[DateStatistics]] = Field(default=UNSET, alias="GroupedByDate")
    """Represents a list of map of dates with a count of total findings generated on each date per severity level."""

    grouped_by_finding_type: Optional[list[FindingTypeStatistics]] = Field(default=UNSET, alias="GroupedByFindingType")
    """Represents a list of map of finding types with a count of total findings generated for each type. Based on the
    orderBy parameter, this request returns either the most occurring finding types or the least occurring finding
    types. If the orderBy parameter is ASC, this will represent the least occurring finding types in your account;
    otherwise, this will represent the most occurring finding types. The default value of orderBy is DESC."""

    grouped_by_resource: Optional[list[ResourceStatistics]] = Field(default=UNSET, alias="GroupedByResource")
    """Represents a list of map of top resources with a count of total findings."""

    grouped_by_severity: Optional[list[SeverityStatistics]] = Field(default=UNSET, alias="GroupedBySeverity")
    """Represents a list of map of total findings for each severity level."""


class FindingStatisticsDict(TypedDict):
    count_by_severity: NotRequired[dict[str, int]]
    grouped_by_account: NotRequired[list[AccountStatisticsDict]]
    grouped_by_date: NotRequired[list[DateStatisticsDict]]
    grouped_by_finding_type: NotRequired[list[FindingTypeStatisticsDict]]
    grouped_by_resource: NotRequired[list[ResourceStatisticsDict]]
    grouped_by_severity: NotRequired[list[SeverityStatisticsDict]]
