from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AccessKey(SdkBaseModel):
    principal_id: Optional[str] = Field(default=UNSET, alias="PrincipalId")
    """Principal ID of the user."""

    user_name: Optional[str] = Field(default=UNSET, alias="UserName")
    """Name of the user."""

    user_type: Optional[str] = Field(default=UNSET, alias="UserType")
    """Type of the user."""


class AccessKeyDict(TypedDict):
    principal_id: NotRequired[str]
    user_name: NotRequired[str]
    user_type: NotRequired[str]
