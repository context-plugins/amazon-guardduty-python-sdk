from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .volume_detail import VolumeDetail, VolumeDetailDict


class EbsVolumeDetails(SdkBaseModel):
    scanned_volume_details: Optional[list[VolumeDetail]] = Field(default=UNSET, alias="ScannedVolumeDetails")
    """List of EBS volumes that were scanned."""

    skipped_volume_details: Optional[list[VolumeDetail]] = Field(default=UNSET, alias="SkippedVolumeDetails")
    """List of EBS volumes that were skipped from the malware scan."""


class EbsVolumeDetailsDict(TypedDict):
    scanned_volume_details: NotRequired[list[VolumeDetailDict]]
    skipped_volume_details: NotRequired[list[VolumeDetailDict]]
