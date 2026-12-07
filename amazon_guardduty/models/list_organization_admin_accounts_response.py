from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .admin_account import AdminAccount, AdminAccountDict


class ListOrganizationAdminAccountsResponse(SdkBaseModel):
    admin_accounts: Optional[list[AdminAccount]] = Field(default=UNSET, alias="AdminAccounts")
    """A list of accounts configured as GuardDuty delegated administrators."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The pagination parameter to be used on the next list operation to retrieve more items."""


class ListOrganizationAdminAccountsResponseDict(TypedDict):
    admin_accounts: NotRequired[list[AdminAccountDict]]
    next_token: NotRequired[str]
