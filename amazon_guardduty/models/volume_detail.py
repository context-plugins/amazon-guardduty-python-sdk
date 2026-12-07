from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class VolumeDetail(SdkBaseModel):
    volume_arn: Optional[str] = Field(default=UNSET, alias="VolumeArn")
    """EBS volume ARN information."""

    volume_type: Optional[str] = Field(default=UNSET, alias="VolumeType")
    """The EBS volume type."""

    device_name: Optional[str] = Field(default=UNSET, alias="DeviceName")
    """The device name for the EBS volume."""

    volume_size_in_gb: Optional[int] = Field(default=UNSET, alias="VolumeSizeInGB")
    """EBS volume size in GB."""

    encryption_type: Optional[str] = Field(default=UNSET, alias="EncryptionType")
    """EBS volume encryption type."""

    snapshot_arn: Optional[str] = Field(default=UNSET, alias="SnapshotArn")
    """Snapshot ARN of the EBS volume."""

    kms_key_arn: Optional[str] = Field(default=UNSET, alias="KmsKeyArn")
    """KMS key ARN used to encrypt the EBS volume."""


class VolumeDetailDict(TypedDict):
    volume_arn: NotRequired[str]
    volume_type: NotRequired[str]
    device_name: NotRequired[str]
    volume_size_in_gb: NotRequired[int]
    encryption_type: NotRequired[str]
    snapshot_arn: NotRequired[str]
    kms_key_arn: NotRequired[str]
