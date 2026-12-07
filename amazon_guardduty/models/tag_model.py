from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class TagModel(SdkBaseModel):
    key: Optional[str] = Field(default=UNSET, alias="Key")
    """Describes the key associated with the tag."""

    value: Optional[str] = Field(default=UNSET, alias="Value")
    """Describes the value associated with the tag key."""


class TagModelDict(TypedDict):
    key: NotRequired[str]
    value: NotRequired[str]
