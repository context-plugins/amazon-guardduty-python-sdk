from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .unprocessed_account import UnprocessedAccount, UnprocessedAccountDict


class UpdateMemberDetectorsResponse(SdkBaseModel):
    unprocessed_accounts: list[UnprocessedAccount] = Field(alias="UnprocessedAccounts")
    """A list of member account IDs that were unable to be processed along with an explanation for why they were not
    processed."""


class UpdateMemberDetectorsResponseDict(TypedDict):
    unprocessed_accounts: list[UnprocessedAccountDict]
