from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ScanEc2InstanceWithFindings(SdkBaseModel):
    ebs_volumes: Optional[bool] = Field(default=UNSET, alias="EbsVolumes")
    """Describes the configuration for scanning EBS volumes as data source."""


class ScanEc2InstanceWithFindingsDict(TypedDict):
    ebs_volumes: NotRequired[bool]
