from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .invitation import Invitation, InvitationDict


class ListInvitationsResponse(SdkBaseModel):
    invitations: Optional[list[Invitation]] = Field(default=UNSET, alias="Invitations")
    """A list of invitation descriptions."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The pagination parameter to be used on the next list operation to retrieve more items."""


class ListInvitationsResponseDict(TypedDict):
    invitations: NotRequired[list[InvitationDict]]
    next_token: NotRequired[str]
