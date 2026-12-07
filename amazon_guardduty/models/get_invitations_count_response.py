from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GetInvitationsCountResponse(SdkBaseModel):
    invitations_count: Optional[int] = Field(default=UNSET, alias="InvitationsCount")
    """The number of received invitations."""


class GetInvitationsCountResponseDict(TypedDict):
    invitations_count: NotRequired[int]
