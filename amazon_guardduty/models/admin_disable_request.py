from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class AdminDisableRequest(SdkBaseModel):
    admin_account_id: str = Field(alias="AdminAccountId")
    """The Amazon Web Services Account ID for the organizations account to be disabled as a GuardDuty delegated
    administrator."""


class AdminDisableRequestDict(TypedDict):
    admin_account_id: str
