from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DefaultServerSideEncryption(SdkBaseModel):
    encryption_type: Optional[str] = Field(default=UNSET, alias="EncryptionType")
    """The type of encryption used for objects within the S3 bucket."""

    kms_master_key_arn: Optional[str] = Field(default=UNSET, alias="KmsMasterKeyArn")
    """The Amazon Resource Name (ARN) of the KMS encryption key. Only available if the bucket EncryptionType is
    aws:kms."""


class DefaultServerSideEncryptionDict(TypedDict):
    encryption_type: NotRequired[str]
    kms_master_key_arn: NotRequired[str]
