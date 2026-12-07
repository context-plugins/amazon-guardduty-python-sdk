from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .unprocessed_account import UnprocessedAccount, UnprocessedAccountDict


class StartMonitoringMembersResponse(SdkBaseModel):
    unprocessed_accounts: list[UnprocessedAccount] = Field(alias="UnprocessedAccounts")
    """A list of objects that contain the unprocessed account and a result string that explains why it was
    unprocessed."""


class StartMonitoringMembersResponseDict(TypedDict):
    unprocessed_accounts: list[UnprocessedAccountDict]
