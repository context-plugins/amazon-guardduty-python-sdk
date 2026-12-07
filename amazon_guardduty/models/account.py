from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Account(SdkBaseModel):
    uid: str = Field(alias="Uid")
    """The Amazon Web Services account ID within which the activity took place. This may differ from the account that
    owns the user identity."""

    name: Optional[str] = Field(default=UNSET, alias="Name")
    """Name of the member's Amazon Web Services account."""


class AccountDict(TypedDict):
    uid: str
    name: NotRequired[str]
