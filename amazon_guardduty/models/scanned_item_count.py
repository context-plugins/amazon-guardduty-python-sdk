from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ScannedItemCount(SdkBaseModel):
    total_gb: Optional[int] = Field(default=UNSET, alias="TotalGb")
    """Total GB of files scanned for malware."""

    files: Optional[int] = Field(default=UNSET, alias="Files")
    """Number of files scanned."""

    volumes: Optional[int] = Field(default=UNSET, alias="Volumes")
    """Total number of scanned volumes."""


class ScannedItemCountDict(TypedDict):
    total_gb: NotRequired[int]
    files: NotRequired[int]
    volumes: NotRequired[int]
