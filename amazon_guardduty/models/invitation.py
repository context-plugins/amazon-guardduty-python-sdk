from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Invitation(SdkBaseModel):
    account_id: Optional[str] = Field(default=UNSET, alias="AccountId")
    """The ID of the account that the invitation was sent from."""

    invitation_id: Optional[str] = Field(default=UNSET, alias="InvitationId")
    """The ID of the invitation. This value is used to validate the inviter account to the member account."""

    relationship_status: Optional[str] = Field(default=UNSET, alias="RelationshipStatus")
    """The status of the relationship between the inviter and invitee accounts."""

    invited_at: Optional[str] = Field(default=UNSET, alias="InvitedAt")
    """The timestamp when the invitation was sent."""


class InvitationDict(TypedDict):
    account_id: NotRequired[str]
    invitation_id: NotRequired[str]
    relationship_status: NotRequired[str]
    invited_at: NotRequired[str]
