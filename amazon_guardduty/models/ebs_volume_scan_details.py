from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.scan_type import ScanTypeOrStr
from .scan_detections import ScanDetections, ScanDetectionsDict


class EbsVolumeScanDetails(SdkBaseModel):
    scan_id: Optional[str] = Field(default=UNSET, alias="ScanId")
    """Unique Id of the malware scan that generated the finding."""

    scan_started_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="ScanStartedAt")
    """Returns the start date and time of the malware scan."""

    scan_completed_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="ScanCompletedAt")
    """Returns the completion date and time of the malware scan."""

    trigger_finding_id: Optional[str] = Field(default=UNSET, alias="TriggerFindingId")
    """GuardDuty finding ID that triggered a malware scan."""

    sources: Optional[list[str]] = Field(default=UNSET, alias="Sources")
    """Contains list of threat intelligence sources used to detect threats."""

    scan_detections: Optional[ScanDetections] = Field(default=UNSET, alias="ScanDetections")
    scan_type: Optional[ScanTypeOrStr] = Field(default=UNSET, alias="ScanType")
    """Specifies the scan type that invoked the malware scan."""


class EbsVolumeScanDetailsDict(TypedDict):
    scan_id: NotRequired[str]
    scan_started_at: NotRequired[RFC3339DateTime]
    scan_completed_at: NotRequired[RFC3339DateTime]
    trigger_finding_id: NotRequired[str]
    sources: NotRequired[list[str]]
    scan_detections: NotRequired[ScanDetectionsDict]
    scan_type: NotRequired[ScanTypeOrStr]
