from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .create_s3_bucket_resource import CreateS3BucketResource, CreateS3BucketResourceDict


class CreateProtectedResource(SdkBaseModel):
    s3_bucket: Optional[CreateS3BucketResource] = Field(default=UNSET, alias="S3Bucket")


class CreateProtectedResourceDict(TypedDict):
    s3_bucket: NotRequired[CreateS3BucketResourceDict]
