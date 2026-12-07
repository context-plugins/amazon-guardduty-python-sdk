from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .investigation_summary import InvestigationSummary, InvestigationSummaryDict


class ListInvestigationsResponse(SdkBaseModel):
    investigations: list[InvestigationSummary] = Field(alias="Investigations")
    """A list of investigation summaries associated with the specified detector."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The pagination parameter to be used on the next list operation to retrieve more items."""


class ListInvestigationsResponseDict(TypedDict):
    investigations: list[InvestigationSummaryDict]
    next_token: NotRequired[str]
