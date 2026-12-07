from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DetectorMasterRequest(SdkBaseModel):
    master_id: str = Field(alias="MasterId")
    """The account ID of the GuardDuty administrator account whose invitation you're accepting."""

    invitation_id: str = Field(alias="InvitationId")
    """The value that is used to validate the administrator account to the member account."""


class DetectorMasterRequestDict(TypedDict):
    master_id: str
    invitation_id: str
