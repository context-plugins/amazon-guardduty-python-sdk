from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .coverage_resource import CoverageResource, CoverageResourceDict


class ListCoverageResponse(SdkBaseModel):
    resources: list[CoverageResource] = Field(alias="Resources")
    """A list of resources and their attributes providing cluster details."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The pagination parameter to be used on the next list operation to retrieve more items."""


class ListCoverageResponseDict(TypedDict):
    resources: list[CoverageResourceDict]
    next_token: NotRequired[str]
