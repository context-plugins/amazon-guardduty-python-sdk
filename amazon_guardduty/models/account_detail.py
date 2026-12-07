from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class AccountDetail(SdkBaseModel):
    account_id: str = Field(alias="AccountId")
    """The member account ID."""

    email: str = Field(alias="Email")
    r"""The email address of the member account. The following list includes the rules for a valid email address: The
    email address must be a minimum of 6 and a maximum of 64 characters long. All characters must be 7-bit ASCII
    characters. There must be one and only one @ symbol, which separates the local name from the domain name. The local
    name can't contain any of the following characters: whitespace, " ' ( ) &lt; &gt; [ ] : ' , \ | % &amp; The local
    name can't begin with a dot (.). The domain name can consist of only the characters [a-z], [A-Z], [0-9], hyphen (-),
    or dot (.). The domain name can't"""


class AccountDetailDict(TypedDict):
    account_id: str
    email: str
