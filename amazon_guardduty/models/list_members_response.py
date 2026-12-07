from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .member import Member, MemberDict


class ListMembersResponse(SdkBaseModel):
    members: Optional[list[Member]] = Field(default=UNSET, alias="Members")
    """A list of members. The values for email and invitedAt are available only if the member accounts are added by
    invitation."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The pagination parameter to be used on the next list operation to retrieve more items."""


class ListMembersResponseDict(TypedDict):
    members: NotRequired[list[MemberDict]]
    next_token: NotRequired[str]
