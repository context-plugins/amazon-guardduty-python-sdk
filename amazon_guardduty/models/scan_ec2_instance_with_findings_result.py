from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .ebs_volumes_result import EbsVolumesResult, EbsVolumesResultDict


class ScanEc2InstanceWithFindingsResult(SdkBaseModel):
    ebs_volumes: Optional[EbsVolumesResult] = Field(default=UNSET, alias="EbsVolumes")


class ScanEc2InstanceWithFindingsResultDict(TypedDict):
    ebs_volumes: NotRequired[EbsVolumesResultDict]
