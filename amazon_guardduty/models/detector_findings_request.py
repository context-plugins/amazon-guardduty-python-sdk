from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .finding_criteria import FindingCriteria, FindingCriteriaDict
from .sort_criteria import SortCriteria, SortCriteriaDict


class DetectorFindingsRequest(SdkBaseModel):
    finding_criteria: Optional[FindingCriteria] = Field(default=UNSET, alias="FindingCriteria")
    sort_criteria: Optional[SortCriteria] = Field(default=UNSET, alias="SortCriteria")
    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """You can use this parameter to indicate the maximum number of items you want in the response. The default value is
    50. The maximum value is 50."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """You can use this parameter when paginating results. Set the value of this parameter to null on your first call to
    the list action. For subsequent calls to the action, fill nextToken in the request with the value of NextToken from
    the previous response to continue listing data."""


class DetectorFindingsRequestDict(TypedDict):
    finding_criteria: NotRequired[FindingCriteriaDict]
    sort_criteria: NotRequired[SortCriteriaDict]
    max_results: NotRequired[int]
    next_token: NotRequired[str]
