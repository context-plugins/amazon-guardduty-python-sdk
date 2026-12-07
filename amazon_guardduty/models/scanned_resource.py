from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.scan_status_reason import ScanStatusReasonOrStr
from .enums.scanned_resource_status import ScannedResourceStatusOrStr
from .enums.scanned_resource_type import ScannedResourceTypeOrStr
from .scanned_resource_details import ScannedResourceDetails, ScannedResourceDetailsDict


class ScannedResource(SdkBaseModel):
    scanned_resource_arn: Optional[str] = Field(default=UNSET, alias="ScannedResourceArn")
    """Amazon Resource Name (ARN) of the scanned resource."""

    scanned_resource_type: Optional[ScannedResourceTypeOrStr] = Field(default=UNSET, alias="ScannedResourceType")
    """The resource type of the scanned resource."""

    scanned_resource_status: Optional[ScannedResourceStatusOrStr] = Field(default=UNSET, alias="ScannedResourceStatus")
    """The status of the scanned resource."""

    scan_status_reason: Optional[ScanStatusReasonOrStr] = Field(default=UNSET, alias="ScanStatusReason")
    """The reason for the scan status of this particular resource, if applicable."""

    resource_details: Optional[ScannedResourceDetails] = Field(default=UNSET, alias="ResourceDetails")


class ScannedResourceDict(TypedDict):
    scanned_resource_arn: NotRequired[str]
    scanned_resource_type: NotRequired[ScannedResourceTypeOrStr]
    scanned_resource_status: NotRequired[ScannedResourceStatusOrStr]
    scan_status_reason: NotRequired[ScanStatusReasonOrStr]
    resource_details: NotRequired[ScannedResourceDetailsDict]
