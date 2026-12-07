from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class OrganizationEbsVolumesResult(SdkBaseModel):
    auto_enable: Optional[bool] = Field(default=UNSET, alias="AutoEnable")
    """An object that contains the status of whether scanning EBS volumes should be auto-enabled for new members joining
    the organization."""


class OrganizationEbsVolumesResultDict(TypedDict):
    auto_enable: NotRequired[bool]
