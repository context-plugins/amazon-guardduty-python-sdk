from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class UnprocessedAccount(SdkBaseModel):
    account_id: str = Field(alias="AccountId")
    """The Amazon Web Services account ID."""

    result: str = Field(alias="Result")
    """A reason why the account hasn't been processed."""


class UnprocessedAccountDict(TypedDict):
    account_id: str
    result: str
