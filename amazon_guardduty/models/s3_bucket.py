from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.public_read_access import PublicReadAccessOrStr
from .enums.public_write_access import PublicWriteAccessOrStr
from .public_access_configuration import PublicAccessConfiguration, PublicAccessConfigurationDict


class S3Bucket(SdkBaseModel):
    owner_id: Optional[str] = Field(default=UNSET, alias="OwnerId")
    """The owner ID of the associated S3Amazon S3bucket."""

    created_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreatedAt")
    """The timestamp at which the Amazon S3 bucket was created."""

    encryption_type: Optional[str] = Field(default=UNSET, alias="EncryptionType")
    """The type of encryption used for the Amazon S3 buckets and its objects. For more information, see Protecting data
    with server-side encryption in the Amazon S3 User Guide."""

    encryption_key_arn: Optional[str] = Field(default=UNSET, alias="EncryptionKeyArn")
    """The Amazon Resource Name (ARN) of the encryption key that is used to encrypt the Amazon S3 bucket and its
    objects."""

    effective_permission: Optional[str] = Field(default=UNSET, alias="EffectivePermission")
    """Describes the effective permissions on this S3 bucket, after factoring all the attached policies."""

    public_read_access: Optional[PublicReadAccessOrStr] = Field(default=UNSET, alias="PublicReadAccess")
    """Indicates whether or not the public read access is allowed for an Amazon S3 bucket."""

    public_write_access: Optional[PublicWriteAccessOrStr] = Field(default=UNSET, alias="PublicWriteAccess")
    """Indicates whether or not the public write access is allowed for an Amazon S3 bucket."""

    account_public_access: Optional[PublicAccessConfiguration] = Field(default=UNSET, alias="AccountPublicAccess")
    bucket_public_access: Optional[PublicAccessConfiguration] = Field(default=UNSET, alias="BucketPublicAccess")
    s3_object_uids: Optional[list[str]] = Field(default=UNSET, alias="S3ObjectUids")
    """Represents a list of Amazon S3 object identifiers."""


class S3BucketDict(TypedDict):
    owner_id: NotRequired[str]
    created_at: NotRequired[RFC3339DateTime]
    encryption_type: NotRequired[str]
    encryption_key_arn: NotRequired[str]
    effective_permission: NotRequired[str]
    public_read_access: NotRequired[PublicReadAccessOrStr]
    public_write_access: NotRequired[PublicWriteAccessOrStr]
    account_public_access: NotRequired[PublicAccessConfigurationDict]
    bucket_public_access: NotRequired[PublicAccessConfigurationDict]
    s3_object_uids: NotRequired[list[str]]
