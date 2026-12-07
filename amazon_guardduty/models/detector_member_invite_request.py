from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DetectorMemberInviteRequest(SdkBaseModel):
    account_ids: list[str] = Field(alias="AccountIds")
    """A list of account IDs of the accounts that you want to invite to GuardDuty as members."""

    disable_email_notification: Optional[bool] = Field(default=UNSET, alias="DisableEmailNotification")
    """A Boolean value that specifies whether you want to disable email notification to the accounts that you are
    inviting to GuardDuty as members."""

    message: Optional[str] = Field(default=UNSET, alias="Message")
    """The invitation message that you want to send to the accounts that you're inviting to GuardDuty as members."""


class DetectorMemberInviteRequestDict(TypedDict):
    account_ids: list[str]
    disable_email_notification: NotRequired[bool]
    message: NotRequired[str]
