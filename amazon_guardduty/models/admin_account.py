from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.admin_status import AdminStatusOrStr


class AdminAccount(SdkBaseModel):
    admin_account_id: Optional[str] = Field(default=UNSET, alias="AdminAccountId")
    """The Amazon Web Services account ID for the account."""

    admin_status: Optional[AdminStatusOrStr] = Field(default=UNSET, alias="AdminStatus")
    """Indicates whether the account is enabled as the delegated administrator."""


class AdminAccountDict(TypedDict):
    admin_account_id: NotRequired[str]
    admin_status: NotRequired[AdminStatusOrStr]
