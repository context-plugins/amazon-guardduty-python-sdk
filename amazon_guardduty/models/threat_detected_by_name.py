from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .scan_threat_name import ScanThreatName, ScanThreatNameDict


class ThreatDetectedByName(SdkBaseModel):
    item_count: Optional[int] = Field(default=UNSET, alias="ItemCount")
    """Total number of infected files identified."""

    unique_threat_name_count: Optional[int] = Field(default=UNSET, alias="UniqueThreatNameCount")
    """Total number of unique threats by name identified, as part of the malware scan."""

    shortened: Optional[bool] = Field(default=UNSET, alias="Shortened")
    """Flag to determine if the finding contains every single infected file-path and/or every threat."""

    threat_names: Optional[list[ScanThreatName]] = Field(default=UNSET, alias="ThreatNames")
    """List of identified threats with details, organized by threat name."""


class ThreatDetectedByNameDict(TypedDict):
    item_count: NotRequired[int]
    unique_threat_name_count: NotRequired[int]
    shortened: NotRequired[bool]
    threat_names: NotRequired[list[ScanThreatNameDict]]
