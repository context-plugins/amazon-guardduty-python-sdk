from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .unprocessed_account import UnprocessedAccount, UnprocessedAccountDict


class DeleteMembersResponse(SdkBaseModel):
    unprocessed_accounts: list[UnprocessedAccount] = Field(alias="UnprocessedAccounts")
    """The accounts that could not be processed."""


class DeleteMembersResponseDict(TypedDict):
    unprocessed_accounts: list[UnprocessedAccountDict]
