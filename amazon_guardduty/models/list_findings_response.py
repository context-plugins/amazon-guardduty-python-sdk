from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListFindingsResponse(SdkBaseModel):
    finding_ids: list[str] = Field(alias="FindingIds")
    """The IDs of the findings that you're listing."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The pagination parameter to be used on the next list operation to retrieve more items."""


class ListFindingsResponseDict(TypedDict):
    finding_ids: list[str]
    next_token: NotRequired[str]
