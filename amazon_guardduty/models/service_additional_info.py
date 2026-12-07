from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ServiceAdditionalInfo(SdkBaseModel):
    value: Optional[str] = Field(default=UNSET, alias="Value")
    """This field specifies the value of the additional information."""

    type_: Optional[str] = Field(default=UNSET, alias="Type")
    """Describes the type of the additional information."""


class ServiceAdditionalInfoDict(TypedDict):
    value: NotRequired[str]
    type_: NotRequired[str]
