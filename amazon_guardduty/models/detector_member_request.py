from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .account_detail import AccountDetail, AccountDetailDict


class DetectorMemberRequest(SdkBaseModel):
    account_details: list[AccountDetail] = Field(alias="AccountDetails")
    """A list of account ID and email address pairs of the accounts that you want to associate with the GuardDuty
    administrator account."""


class DetectorMemberRequestDict(TypedDict):
    account_details: list[AccountDetailDict]
