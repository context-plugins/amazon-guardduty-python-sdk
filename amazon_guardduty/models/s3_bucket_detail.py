from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .default_server_side_encryption import DefaultServerSideEncryption, DefaultServerSideEncryptionDict
from .owner import Owner, OwnerDict
from .public_access import PublicAccess, PublicAccessDict
from .s3_object_detail import S3ObjectDetail, S3ObjectDetailDict
from .tag_model import TagModel, TagModelDict


class S3BucketDetail(SdkBaseModel):
    arn: Optional[str] = Field(default=UNSET, alias="Arn")
    """The Amazon Resource Name (ARN) of the S3 bucket."""

    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The name of the S3 bucket."""

    type_: Optional[str] = Field(default=UNSET, alias="Type")
    """Describes whether the bucket is a source or destination bucket."""

    created_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreatedAt")
    """The date and time the bucket was created at."""

    owner: Optional[Owner] = Field(default=UNSET, alias="Owner")
    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """All tags attached to the S3 bucket"""

    default_server_side_encryption: Optional[DefaultServerSideEncryption] = Field(
        default=UNSET, alias="DefaultServerSideEncryption"
    )
    public_access: Optional[PublicAccess] = Field(default=UNSET, alias="PublicAccess")
    s3_object_details: Optional[list[S3ObjectDetail]] = Field(default=UNSET, alias="S3ObjectDetails")
    """Information about the S3 object that was scanned."""


class S3BucketDetailDict(TypedDict):
    arn: NotRequired[str]
    name: NotRequired[str]
    type_: NotRequired[str]
    created_at: NotRequired[RFC3339DateTime]
    owner: NotRequired[OwnerDict]
    tags: NotRequired[list[TagModelDict]]
    default_server_side_encryption: NotRequired[DefaultServerSideEncryptionDict]
    public_access: NotRequired[PublicAccessDict]
    s3_object_details: NotRequired[list[S3ObjectDetailDict]]
