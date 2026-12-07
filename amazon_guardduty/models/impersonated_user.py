from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ImpersonatedUser(SdkBaseModel):
    username: Optional[str] = Field(default=UNSET, alias="Username")
    """Information about the username that was being impersonated."""

    groups: Optional[list[str]] = Field(default=UNSET, alias="Groups")
    """The group to which the user name belongs."""


class ImpersonatedUserDict(TypedDict):
    username: NotRequired[str]
    groups: NotRequired[list[str]]
