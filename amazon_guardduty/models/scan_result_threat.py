from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.source import SourceOrStr
from .item_details import ItemDetails, ItemDetailsDict


class ScanResultThreat(SdkBaseModel):
    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The name of the detected threat."""

    source: Optional[SourceOrStr] = Field(default=UNSET, alias="Source")
    """The source that detected this threat."""

    count: Optional[int] = Field(default=UNSET, alias="Count")
    """The number of instances of this threat that were detected."""

    hash: Optional[str] = Field(default=UNSET, alias="Hash")
    """The hash value associated with the detected threat."""

    item_details: Optional[list[ItemDetails]] = Field(default=UNSET, alias="ItemDetails")
    """Additional information about where this threat was detected."""


class ScanResultThreatDict(TypedDict):
    name: NotRequired[str]
    source: NotRequired[SourceOrStr]
    count: NotRequired[int]
    hash: NotRequired[str]
    item_details: NotRequired[list[ItemDetailsDict]]
