from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListTrustedEntitySetsResponse(SdkBaseModel):
    trusted_entity_set_ids: list[str] = Field(alias="TrustedEntitySetIds")
    """The IDs of the trusted entity set resources."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The pagination parameter to be used on the next list operation to retrieve more items."""


class ListTrustedEntitySetsResponseDict(TypedDict):
    trusted_entity_set_ids: list[str]
    next_token: NotRequired[str]
