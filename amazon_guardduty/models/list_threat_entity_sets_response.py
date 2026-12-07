from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListThreatEntitySetsResponse(SdkBaseModel):
    threat_entity_set_ids: list[str] = Field(alias="ThreatEntitySetIds")
    """The IDs of the threat entity set resources."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The pagination parameter to be used on the next list operation to retrieve more items."""


class ListThreatEntitySetsResponseDict(TypedDict):
    threat_entity_set_ids: list[str]
    next_token: NotRequired[str]
