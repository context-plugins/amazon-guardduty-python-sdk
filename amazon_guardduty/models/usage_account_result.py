from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .total import Total, TotalDict


class UsageAccountResult(SdkBaseModel):
    account_id: Optional[str] = Field(default=UNSET, alias="AccountId")
    """The Account ID that generated usage."""

    total: Optional[Total] = Field(default=UNSET, alias="Total")


class UsageAccountResultDict(TypedDict):
    account_id: NotRequired[str]
    total: NotRequired[TotalDict]
