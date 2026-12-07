from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Administrator(SdkBaseModel):
    account_id: Optional[str] = Field(default=UNSET, alias="AccountId")
    """The ID of the account used as the administrator account."""

    invitation_id: Optional[str] = Field(default=UNSET, alias="InvitationId")
    """The value that is used to validate the administrator account to the member account."""

    relationship_status: Optional[str] = Field(default=UNSET, alias="RelationshipStatus")
    """The status of the relationship between the administrator and member accounts."""

    invited_at: Optional[str] = Field(default=UNSET, alias="InvitedAt")
    """The timestamp when the invitation was sent."""


class AdministratorDict(TypedDict):
    account_id: NotRequired[str]
    invitation_id: NotRequired[str]
    relationship_status: NotRequired[str]
    invited_at: NotRequired[str]
