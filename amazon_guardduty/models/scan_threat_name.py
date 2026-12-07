from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .scan_file_path import ScanFilePath, ScanFilePathDict


class ScanThreatName(SdkBaseModel):
    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The name of the identified threat."""

    severity: Optional[str] = Field(default=UNSET, alias="Severity")
    """Severity of threat identified as part of the malware scan."""

    item_count: Optional[int] = Field(default=UNSET, alias="ItemCount")
    """Total number of files infected with given threat."""

    file_paths: Optional[list[ScanFilePath]] = Field(default=UNSET, alias="FilePaths")
    """List of infected files in EBS volume with details."""


class ScanThreatNameDict(TypedDict):
    name: NotRequired[str]
    severity: NotRequired[str]
    item_count: NotRequired[int]
    file_paths: NotRequired[list[ScanFilePathDict]]
