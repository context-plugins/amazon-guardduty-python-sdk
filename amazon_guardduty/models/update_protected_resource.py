from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .update_s3_bucket_resource import UpdateS3BucketResource, UpdateS3BucketResourceDict


class UpdateProtectedResource(SdkBaseModel):
    s3_bucket: Optional[UpdateS3BucketResource] = Field(default=UNSET, alias="S3Bucket")


class UpdateProtectedResourceDict(TypedDict):
    s3_bucket: NotRequired[UpdateS3BucketResourceDict]
