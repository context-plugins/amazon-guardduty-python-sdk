from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .ebs_snapshot import EbsSnapshot, EbsSnapshotDict
from .volume_detail import VolumeDetail, VolumeDetailDict


class ScannedResourceDetails(SdkBaseModel):
    ebs_volume: Optional[VolumeDetail] = Field(default=UNSET, alias="EbsVolume")
    ebs_snapshot: Optional[EbsSnapshot] = Field(default=UNSET, alias="EbsSnapshot")


class ScannedResourceDetailsDict(TypedDict):
    ebs_volume: NotRequired[VolumeDetailDict]
    ebs_snapshot: NotRequired[EbsSnapshotDict]
