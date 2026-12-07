from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .account import Account, AccountDict


class User(SdkBaseModel):
    name: str = Field(alias="Name")
    """The name of the user."""

    uid: str = Field(alias="Uid")
    """The unique identifier of the user."""

    type_: str = Field(alias="Type")
    """The type of the user."""

    credential_uid: Optional[str] = Field(default=UNSET, alias="CredentialUid")
    """The credentials of the user ID."""

    account: Optional[Account] = Field(default=UNSET, alias="Account")


class UserDict(TypedDict):
    name: str
    uid: str
    type_: str
    credential_uid: NotRequired[str]
    account: NotRequired[AccountDict]
