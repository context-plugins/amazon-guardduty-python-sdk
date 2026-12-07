from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AccessKeyDetails(SdkBaseModel):
    access_key_id: Optional[str] = Field(default=UNSET, alias="AccessKeyId")
    """The access key ID of the user."""

    principal_id: Optional[str] = Field(default=UNSET, alias="PrincipalId")
    """The principal ID of the user."""

    user_name: Optional[str] = Field(default=UNSET, alias="UserName")
    """The name of the user."""

    user_type: Optional[str] = Field(default=UNSET, alias="UserType")
    """The type of the user."""


class AccessKeyDetailsDict(TypedDict):
    access_key_id: NotRequired[str]
    principal_id: NotRequired[str]
    user_name: NotRequired[str]
    user_type: NotRequired[str]
