from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .item_details import ItemDetails, ItemDetailsDict
from .item_path import ItemPath, ItemPathDict


class Threat(SdkBaseModel):
    name: Optional[str] = Field(default=UNSET, alias="Name")
    """Name of the detected threat that caused GuardDuty to generate this finding."""

    source: Optional[str] = Field(default=UNSET, alias="Source")
    """Source of the threat that generated this finding."""

    item_paths: Optional[list[ItemPath]] = Field(default=UNSET, alias="ItemPaths")
    """Information about the nested item path and hash of the protected resource."""

    count: Optional[int] = Field(default=UNSET, alias="Count")
    """The number of occurrences of this specific threat detected during the scan."""

    hash: Optional[str] = Field(default=UNSET, alias="Hash")
    """The hash identifier of the detected malware threat."""

    item_details: Optional[list[ItemDetails]] = Field(default=UNSET, alias="ItemDetails")
    """Detailed information about the detected malware threat."""


class ThreatDict(TypedDict):
    name: NotRequired[str]
    source: NotRequired[str]
    item_paths: NotRequired[list[ItemPathDict]]
    count: NotRequired[int]
    hash: NotRequired[str]
    item_details: NotRequired[list[ItemDetailsDict]]
