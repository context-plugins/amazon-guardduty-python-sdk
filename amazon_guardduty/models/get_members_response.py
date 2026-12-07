from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .member import Member, MemberDict
from .unprocessed_account import UnprocessedAccount, UnprocessedAccountDict


class GetMembersResponse(SdkBaseModel):
    members: list[Member] = Field(alias="Members")
    """A list of members."""

    unprocessed_accounts: list[UnprocessedAccount] = Field(alias="UnprocessedAccounts")
    """A list of objects that contain the unprocessed account and a result string that explains why it was
    unprocessed."""


class GetMembersResponseDict(TypedDict):
    members: list[MemberDict]
    unprocessed_accounts: list[UnprocessedAccountDict]
