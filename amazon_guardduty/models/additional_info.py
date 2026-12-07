from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AdditionalInfo(SdkBaseModel):
    version_id: Optional[str] = Field(default=UNSET, alias="VersionId")
    """The version ID of the S3 object, if applicable."""

    device_name: Optional[str] = Field(default=UNSET, alias="DeviceName")
    """The device name of the EBS volume, if applicable."""


class AdditionalInfoDict(TypedDict):
    version_id: NotRequired[str]
    device_name: NotRequired[str]
