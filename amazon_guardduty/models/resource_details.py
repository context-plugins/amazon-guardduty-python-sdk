from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ResourceDetails(SdkBaseModel):
    instance_arn: Optional[str] = Field(default=UNSET, alias="InstanceArn")
    """Instance ARN that was scanned in the scan entry."""


class ResourceDetailsDict(TypedDict):
    instance_arn: NotRequired[str]
