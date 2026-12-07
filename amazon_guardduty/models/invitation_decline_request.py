from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class InvitationDeclineRequest(SdkBaseModel):
    account_ids: list[str] = Field(alias="AccountIds")
    """A list of account IDs of the Amazon Web Services accounts that sent invitations to the current member account
    that you want to decline invitations from."""


class InvitationDeclineRequestDict(TypedDict):
    account_ids: list[str]
