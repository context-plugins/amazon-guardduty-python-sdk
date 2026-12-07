from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.feature import FeatureOrStr
from .usage_top_account_result import UsageTopAccountResult, UsageTopAccountResultDict


class UsageTopAccountsResult(SdkBaseModel):
    feature: Optional[FeatureOrStr] = Field(default=UNSET, alias="Feature")
    """Features by which you can generate the usage statistics. RDS_LOGIN_EVENTS is currently not supported with
    topAccountsByFeature."""

    accounts: Optional[list[UsageTopAccountResult]] = Field(default=UNSET, alias="Accounts")
    """The accounts that contributed to the total usage cost."""


class UsageTopAccountsResultDict(TypedDict):
    feature: NotRequired[FeatureOrStr]
    accounts: NotRequired[list[UsageTopAccountResultDict]]
