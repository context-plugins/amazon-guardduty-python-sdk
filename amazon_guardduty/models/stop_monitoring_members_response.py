from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .unprocessed_account import UnprocessedAccount, UnprocessedAccountDict


class StopMonitoringMembersResponse(SdkBaseModel):
    unprocessed_accounts: list[UnprocessedAccount] = Field(alias="UnprocessedAccounts")
    """A list of objects that contain an accountId for each account that could not be processed, and a result string
    that indicates why the account was not processed."""


class StopMonitoringMembersResponseDict(TypedDict):
    unprocessed_accounts: list[UnprocessedAccountDict]
