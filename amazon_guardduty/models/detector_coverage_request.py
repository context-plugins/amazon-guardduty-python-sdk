from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .coverage_filter_criteria import CoverageFilterCriteria, CoverageFilterCriteriaDict
from .coverage_sort_criteria import CoverageSortCriteria, CoverageSortCriteriaDict


class DetectorCoverageRequest(SdkBaseModel):
    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """A token to use for paginating results that are returned in the response. Set the value of this parameter to null
    for the first request to a list action. For subsequent calls, use the NextToken value returned from the previous
    request to continue listing results after the first page."""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The maximum number of results to return in the response."""

    filter_criteria: Optional[CoverageFilterCriteria] = Field(default=UNSET, alias="FilterCriteria")
    sort_criteria: Optional[CoverageSortCriteria] = Field(default=UNSET, alias="SortCriteria")


class DetectorCoverageRequestDict(TypedDict):
    next_token: NotRequired[str]
    max_results: NotRequired[int]
    filter_criteria: NotRequired[CoverageFilterCriteriaDict]
    sort_criteria: NotRequired[CoverageSortCriteriaDict]
