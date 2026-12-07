from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DestinationProperties(SdkBaseModel):
    destination_arn: Optional[str] = Field(default=UNSET, alias="DestinationArn")
    """The ARN of the resource to publish to. To specify an S3 bucket folder use the following format:
    arn:aws:s3:::DOC-EXAMPLE-BUCKET/myFolder/"""

    kms_key_arn: Optional[str] = Field(default=UNSET, alias="KmsKeyArn")
    """The ARN of the KMS key to use for encryption."""

    expected_bucket_owner: Optional[str] = Field(default=UNSET, alias="ExpectedBucketOwner")
    """The 12-digit Amazon Web Services account ID of the account that owns the Amazon S3 bucket specified in the
    DestinationArn parameter. When you provide this value, GuardDuty verifies that the specified account owns the bucket
    before it exports findings. If the account ID doesn't match the actual owner of the bucket, GuardDuty doesn't export
    findings to that bucket. This helps prevent GuardDuty from exporting your findings to a bucket that a different
    Amazon Web Services account owns (for example, if the original bucket was deleted and its name was later claimed by
    another account). If you don't"""


class DestinationPropertiesDict(TypedDict):
    destination_arn: NotRequired[str]
    kms_key_arn: NotRequired[str]
    expected_bucket_owner: NotRequired[str]
