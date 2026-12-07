from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ScanConditionPair(SdkBaseModel):
    key: str = Field(alias="Key")
    """Represents the key in the map condition."""

    value: Optional[str] = Field(default=UNSET, alias="Value")
    """Represents optional value in the map condition. If not specified, only the key will be matched."""


class ScanConditionPairDict(TypedDict):
    key: str
    value: NotRequired[str]
