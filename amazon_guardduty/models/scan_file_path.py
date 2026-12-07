from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ScanFilePath(SdkBaseModel):
    file_path: Optional[str] = Field(default=UNSET, alias="FilePath")
    """The file path of the infected file."""

    volume_arn: Optional[str] = Field(default=UNSET, alias="VolumeArn")
    """EBS volume ARN details of the infected file."""

    hash: Optional[str] = Field(default=UNSET, alias="Hash")
    """The hash value of the infected file."""

    file_name: Optional[str] = Field(default=UNSET, alias="FileName")
    """File name of the infected file."""


class ScanFilePathDict(TypedDict):
    file_path: NotRequired[str]
    volume_arn: NotRequired[str]
    hash: NotRequired[str]
    file_name: NotRequired[str]
