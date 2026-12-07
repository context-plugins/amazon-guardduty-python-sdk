from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class UpdateS3BucketResource(SdkBaseModel):
    object_prefixes: Optional[list[str]] = Field(default=UNSET, alias="ObjectPrefixes")
    """Information about the specified object prefixes. The S3 object will be scanned only if it belongs to any of the
    specified object prefixes."""


class UpdateS3BucketResourceDict(TypedDict):
    object_prefixes: NotRequired[list[str]]
