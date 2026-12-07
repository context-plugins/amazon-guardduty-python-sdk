from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DetectorAdministratorRequest(SdkBaseModel):
    administrator_id: str = Field(alias="AdministratorId")
    """The account ID of the GuardDuty administrator account whose invitation you're accepting."""

    invitation_id: str = Field(alias="InvitationId")
    """The value that is used to validate the administrator account to the member account."""


class DetectorAdministratorRequestDict(TypedDict):
    administrator_id: str
    invitation_id: str
