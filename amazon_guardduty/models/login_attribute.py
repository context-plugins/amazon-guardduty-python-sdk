from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class LoginAttribute(SdkBaseModel):
    user: Optional[str] = Field(default=UNSET, alias="User")
    """Indicates the user name which attempted to log in."""

    application: Optional[str] = Field(default=UNSET, alias="Application")
    """Indicates the application name used to attempt log in."""

    failed_login_attempts: Optional[int] = Field(default=UNSET, alias="FailedLoginAttempts")
    """Represents the sum of failed (unsuccessful) login attempts made to establish a connection to the database
    instance."""

    successful_login_attempts: Optional[int] = Field(default=UNSET, alias="SuccessfulLoginAttempts")
    """Represents the sum of successful connections (a correct combination of login attributes) made to the database
    instance by the actor."""


class LoginAttributeDict(TypedDict):
    user: NotRequired[str]
    application: NotRequired[str]
    failed_login_attempts: NotRequired[int]
    successful_login_attempts: NotRequired[int]
