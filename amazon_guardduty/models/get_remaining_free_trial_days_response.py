from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .account_free_trial_info import AccountFreeTrialInfo, AccountFreeTrialInfoDict
from .unprocessed_account import UnprocessedAccount, UnprocessedAccountDict


class GetRemainingFreeTrialDaysResponse(SdkBaseModel):
    accounts: Optional[list[AccountFreeTrialInfo]] = Field(default=UNSET, alias="Accounts")
    """The member accounts which were included in a request and were processed successfully."""

    unprocessed_accounts: Optional[list[UnprocessedAccount]] = Field(default=UNSET, alias="UnprocessedAccounts")
    """The member account that was included in a request but for which the request could not be processed."""


class GetRemainingFreeTrialDaysResponseDict(TypedDict):
    accounts: NotRequired[list[AccountFreeTrialInfoDict]]
    unprocessed_accounts: NotRequired[list[UnprocessedAccountDict]]
