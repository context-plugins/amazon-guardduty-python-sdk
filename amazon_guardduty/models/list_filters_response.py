from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListFiltersResponse(SdkBaseModel):
    filter_names: list[str] = Field(alias="FilterNames")
    """A list of filter names."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The pagination parameter to be used on the next list operation to retrieve more items."""


class ListFiltersResponseDict(TypedDict):
    filter_names: list[str]
    next_token: NotRequired[str]
