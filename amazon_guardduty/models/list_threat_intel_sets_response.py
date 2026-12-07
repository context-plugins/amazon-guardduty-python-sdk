from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListThreatIntelSetsResponse(SdkBaseModel):
    threat_intel_set_ids: list[str] = Field(alias="ThreatIntelSetIds")
    """The IDs of the ThreatIntelSet resources."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The pagination parameter to be used on the next list operation to retrieve more items."""


class ListThreatIntelSetsResponseDict(TypedDict):
    threat_intel_set_ids: list[str]
    next_token: NotRequired[str]
