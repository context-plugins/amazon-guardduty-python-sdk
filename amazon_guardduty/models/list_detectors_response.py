from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListDetectorsResponse(SdkBaseModel):
    detector_ids: list[str] = Field(alias="DetectorIds")
    """A list of detector IDs."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The pagination parameter to be used on the next list operation to retrieve more items."""


class ListDetectorsResponseDict(TypedDict):
    detector_ids: list[str]
    next_token: NotRequired[str]
