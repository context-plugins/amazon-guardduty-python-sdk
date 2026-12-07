from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Member(SdkBaseModel):
    account_id: str = Field(alias="AccountId")
    """The ID of the member account."""

    detector_id: Optional[str] = Field(default=UNSET, alias="DetectorId")
    """The detector ID of the member account."""

    master_id: str = Field(alias="MasterId")
    """The administrator account ID."""

    email: str = Field(alias="Email")
    """The email address of the member account."""

    relationship_status: str = Field(alias="RelationshipStatus")
    """The status of the relationship between the member and the administrator."""

    invited_at: Optional[str] = Field(default=UNSET, alias="InvitedAt")
    """The timestamp when the invitation was sent."""

    updated_at: str = Field(alias="UpdatedAt")
    """The last-updated timestamp of the member."""

    administrator_id: Optional[str] = Field(default=UNSET, alias="AdministratorId")
    """The administrator account ID."""


class MemberDict(TypedDict):
    account_id: str
    detector_id: NotRequired[str]
    master_id: str
    email: str
    relationship_status: str
    invited_at: NotRequired[str]
    updated_at: str
    administrator_id: NotRequired[str]
