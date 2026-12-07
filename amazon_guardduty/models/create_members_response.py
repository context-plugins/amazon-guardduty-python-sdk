from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .unprocessed_account import UnprocessedAccount, UnprocessedAccountDict


class CreateMembersResponse(SdkBaseModel):
    unprocessed_accounts: list[UnprocessedAccount] = Field(alias="UnprocessedAccounts")
    """A list of objects that include the accountIds of the unprocessed accounts and a result string that explains why
    each was unprocessed."""


class CreateMembersResponseDict(TypedDict):
    unprocessed_accounts: list[UnprocessedAccountDict]
