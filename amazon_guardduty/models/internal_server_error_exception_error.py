from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class InternalServerErrorExceptionError(SdkBaseModel):
    message: Optional[str] = Field(default=UNSET, alias="Message")
    """The error message."""

    type_: Optional[str] = Field(default=UNSET, alias="Type")
    """The error type."""


class InternalServerErrorExceptionErrorDict(TypedDict):
    message: NotRequired[str]
    type_: NotRequired[str]
