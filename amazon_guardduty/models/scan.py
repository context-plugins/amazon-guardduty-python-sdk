from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.scan_status import ScanStatusOrStr
from .enums.scan_type import ScanTypeOrStr
from .resource_details import ResourceDetails, ResourceDetailsDict
from .scan_result_details import ScanResultDetails, ScanResultDetailsDict
from .trigger_details import TriggerDetails, TriggerDetailsDict
from .volume_detail import VolumeDetail, VolumeDetailDict


class Scan(SdkBaseModel):
    detector_id: Optional[str] = Field(default=UNSET, alias="DetectorId")
    """The unique ID of the detector that is associated with the request. To find the detectorId in the current Region,
    see the Settings page in the GuardDuty console, or run the ListDetectors API."""

    admin_detector_id: Optional[str] = Field(default=UNSET, alias="AdminDetectorId")
    """The unique detector ID of the administrator account that the request is associated with. If the account is an
    administrator, the AdminDetectorId will be the same as the one used for DetectorId. To find the detectorId in the
    current Region, see the Settings page in the GuardDuty console, or run the ListDetectors API."""

    scan_id: Optional[str] = Field(default=UNSET, alias="ScanId")
    """The unique scan ID associated with a scan entry."""

    scan_status: Optional[ScanStatusOrStr] = Field(default=UNSET, alias="ScanStatus")
    """An enum value representing possible scan statuses."""

    failure_reason: Optional[str] = Field(default=UNSET, alias="FailureReason")
    """Represents the reason for FAILED scan status."""

    scan_start_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="ScanStartTime")
    """The timestamp of when the scan was triggered."""

    scan_end_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="ScanEndTime")
    """The timestamp of when the scan was finished."""

    trigger_details: Optional[TriggerDetails] = Field(default=UNSET, alias="TriggerDetails")
    resource_details: Optional[ResourceDetails] = Field(default=UNSET, alias="ResourceDetails")
    scan_result_details: Optional[ScanResultDetails] = Field(default=UNSET, alias="ScanResultDetails")
    account_id: Optional[str] = Field(default=UNSET, alias="AccountId")
    """The ID for the account that belongs to the scan."""

    total_bytes: Optional[int] = Field(default=UNSET, alias="TotalBytes")
    """Represents total bytes that were scanned."""

    file_count: Optional[int] = Field(default=UNSET, alias="FileCount")
    """Represents the number of files that were scanned."""

    attached_volumes: Optional[list[VolumeDetail]] = Field(default=UNSET, alias="AttachedVolumes")
    """List of volumes that were attached to the original instance to be scanned."""

    scan_type: Optional[ScanTypeOrStr] = Field(default=UNSET, alias="ScanType")
    """Specifies the scan type that invoked the malware scan."""


class ScanDict(TypedDict):
    detector_id: NotRequired[str]
    admin_detector_id: NotRequired[str]
    scan_id: NotRequired[str]
    scan_status: NotRequired[ScanStatusOrStr]
    failure_reason: NotRequired[str]
    scan_start_time: NotRequired[RFC3339DateTime]
    scan_end_time: NotRequired[RFC3339DateTime]
    trigger_details: NotRequired[TriggerDetailsDict]
    resource_details: NotRequired[ResourceDetailsDict]
    scan_result_details: NotRequired[ScanResultDetailsDict]
    account_id: NotRequired[str]
    total_bytes: NotRequired[int]
    file_count: NotRequired[int]
    attached_volumes: NotRequired[list[VolumeDetailDict]]
    scan_type: NotRequired[ScanTypeOrStr]
