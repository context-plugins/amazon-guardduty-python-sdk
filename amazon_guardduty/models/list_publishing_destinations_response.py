from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .destination import Destination, DestinationDict


class ListPublishingDestinationsResponse(SdkBaseModel):
    destinations: list[Destination] = Field(alias="Destinations")
    """A Destinations object that includes information about each publishing destination returned."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """A token to use for paginating results that are returned in the response. Set the value of this parameter to null
    for the first request to a list action. For subsequent calls, use the NextToken value returned from the previous
    request to continue listing results after the first page."""


class ListPublishingDestinationsResponseDict(TypedDict):
    destinations: list[DestinationDict]
    next_token: NotRequired[str]
