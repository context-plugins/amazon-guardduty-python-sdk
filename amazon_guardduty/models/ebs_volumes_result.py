from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status_ebs_volumes_result import StatusEbsVolumesResultOrStr


class EbsVolumesResult(SdkBaseModel):
    status: Optional[StatusEbsVolumesResultOrStr] = Field(default=UNSET, alias="Status")
    """Describes whether scanning EBS volumes is enabled as a data source."""

    reason: Optional[str] = Field(default=UNSET, alias="Reason")
    """Specifies the reason why scanning EBS volumes (Malware Protection) was not enabled as a data source."""


class EbsVolumesResultDict(TypedDict):
    status: NotRequired[StatusEbsVolumesResultOrStr]
    reason: NotRequired[str]
