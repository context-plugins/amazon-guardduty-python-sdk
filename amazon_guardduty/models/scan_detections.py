from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .highest_severity_threat_details import HighestSeverityThreatDetails, HighestSeverityThreatDetailsDict
from .scanned_item_count import ScannedItemCount, ScannedItemCountDict
from .threat_detected_by_name import ThreatDetectedByName, ThreatDetectedByNameDict
from .threats_detected_item_count import ThreatsDetectedItemCount, ThreatsDetectedItemCountDict


class ScanDetections(SdkBaseModel):
    scanned_item_count: Optional[ScannedItemCount] = Field(default=UNSET, alias="ScannedItemCount")
    threats_detected_item_count: Optional[ThreatsDetectedItemCount] = Field(
        default=UNSET, alias="ThreatsDetectedItemCount"
    )
    highest_severity_threat_details: Optional[HighestSeverityThreatDetails] = Field(
        default=UNSET, alias="HighestSeverityThreatDetails"
    )
    threat_detected_by_name: Optional[ThreatDetectedByName] = Field(default=UNSET, alias="ThreatDetectedByName")


class ScanDetectionsDict(TypedDict):
    scanned_item_count: NotRequired[ScannedItemCountDict]
    threats_detected_item_count: NotRequired[ThreatsDetectedItemCountDict]
    highest_severity_threat_details: NotRequired[HighestSeverityThreatDetailsDict]
    threat_detected_by_name: NotRequired[ThreatDetectedByNameDict]
