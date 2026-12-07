from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .organization_ebs_volumes import OrganizationEbsVolumes, OrganizationEbsVolumesDict


class OrganizationScanEc2InstanceWithFindings(SdkBaseModel):
    ebs_volumes: Optional[OrganizationEbsVolumes] = Field(default=UNSET, alias="EbsVolumes")


class OrganizationScanEc2InstanceWithFindingsDict(TypedDict):
    ebs_volumes: NotRequired[OrganizationEbsVolumesDict]
