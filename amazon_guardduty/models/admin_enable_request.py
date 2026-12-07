from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class AdminEnableRequest(SdkBaseModel):
    admin_account_id: str = Field(alias="AdminAccountId")
    """The Amazon Web Services account ID for the organization account to be enabled as a GuardDuty delegated
    administrator."""


class AdminEnableRequestDict(TypedDict):
    admin_account_id: str
