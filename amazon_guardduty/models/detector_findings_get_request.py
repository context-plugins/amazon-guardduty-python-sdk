from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .sort_criteria import SortCriteria, SortCriteriaDict


class DetectorFindingsGetRequest(SdkBaseModel):
    finding_ids: list[str] = Field(alias="FindingIds")
    """The IDs of the findings that you want to retrieve."""

    sort_criteria: Optional[SortCriteria] = Field(default=UNSET, alias="SortCriteria")


class DetectorFindingsGetRequestDict(TypedDict):
    finding_ids: list[str]
    sort_criteria: NotRequired[SortCriteriaDict]
