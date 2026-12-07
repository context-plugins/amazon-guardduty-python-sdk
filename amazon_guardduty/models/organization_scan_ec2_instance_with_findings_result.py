from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .organization_ebs_volumes_result import OrganizationEbsVolumesResult, OrganizationEbsVolumesResultDict


class OrganizationScanEc2InstanceWithFindingsResult(SdkBaseModel):
    ebs_volumes: Optional[OrganizationEbsVolumesResult] = Field(default=UNSET, alias="EbsVolumes")


class OrganizationScanEc2InstanceWithFindingsResultDict(TypedDict):
    ebs_volumes: NotRequired[OrganizationEbsVolumesResultDict]
