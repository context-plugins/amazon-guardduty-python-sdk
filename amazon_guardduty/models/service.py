from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .action import Action, ActionDict
from .detection import Detection, DetectionDict
from .ebs_volume_scan_details import EbsVolumeScanDetails, EbsVolumeScanDetailsDict
from .evidence import Evidence, EvidenceDict
from .malware_scan_details import MalwareScanDetails, MalwareScanDetailsDict
from .runtime_details import RuntimeDetails, RuntimeDetailsDict
from .service_additional_info import ServiceAdditionalInfo, ServiceAdditionalInfoDict


class Service(SdkBaseModel):
    action: Optional[Action] = Field(default=UNSET, alias="Action")
    evidence: Optional[Evidence] = Field(default=UNSET, alias="Evidence")
    archived: Optional[bool] = Field(default=UNSET, alias="Archived")
    """Indicates whether this finding is archived."""

    count: Optional[int] = Field(default=UNSET, alias="Count")
    """The total count of the occurrences of this finding type."""

    detector_id: Optional[str] = Field(default=UNSET, alias="DetectorId")
    """The detector ID for the GuardDuty service."""

    event_first_seen: Optional[str] = Field(default=UNSET, alias="EventFirstSeen")
    """The first-seen timestamp of the activity that prompted GuardDuty to generate this finding."""

    event_last_seen: Optional[str] = Field(default=UNSET, alias="EventLastSeen")
    """The last-seen timestamp of the activity that prompted GuardDuty to generate this finding."""

    resource_role: Optional[str] = Field(default=UNSET, alias="ResourceRole")
    """The resource role information for this finding."""

    service_name: Optional[str] = Field(default=UNSET, alias="ServiceName")
    """The name of the Amazon Web Services service (GuardDuty) that generated a finding."""

    user_feedback: Optional[str] = Field(default=UNSET, alias="UserFeedback")
    """Feedback that was submitted about the finding."""

    additional_info: Optional[ServiceAdditionalInfo] = Field(default=UNSET, alias="AdditionalInfo")
    feature_name: Optional[str] = Field(default=UNSET, alias="FeatureName")
    """The name of the feature that generated a finding."""

    ebs_volume_scan_details: Optional[EbsVolumeScanDetails] = Field(default=UNSET, alias="EbsVolumeScanDetails")
    runtime_details: Optional[RuntimeDetails] = Field(default=UNSET, alias="RuntimeDetails")
    detection: Optional[Detection] = Field(default=UNSET, alias="Detection")
    malware_scan_details: Optional[MalwareScanDetails] = Field(default=UNSET, alias="MalwareScanDetails")


class ServiceDict(TypedDict):
    action: NotRequired[ActionDict]
    evidence: NotRequired[EvidenceDict]
    archived: NotRequired[bool]
    count: NotRequired[int]
    detector_id: NotRequired[str]
    event_first_seen: NotRequired[str]
    event_last_seen: NotRequired[str]
    resource_role: NotRequired[str]
    service_name: NotRequired[str]
    user_feedback: NotRequired[str]
    additional_info: NotRequired[ServiceAdditionalInfoDict]
    feature_name: NotRequired[str]
    ebs_volume_scan_details: NotRequired[EbsVolumeScanDetailsDict]
    runtime_details: NotRequired[RuntimeDetailsDict]
    detection: NotRequired[DetectionDict]
    malware_scan_details: NotRequired[MalwareScanDetailsDict]
