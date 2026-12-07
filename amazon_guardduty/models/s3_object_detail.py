from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class S3ObjectDetail(SdkBaseModel):
    object_arn: Optional[str] = Field(default=UNSET, alias="ObjectArn")
    """Amazon Resource Name (ARN) of the S3 object."""

    key: Optional[str] = Field(default=UNSET, alias="Key")
    """Key of the S3 object."""

    e_tag: Optional[str] = Field(default=UNSET, alias="ETag")
    """The entity tag is a hash of the S3 object. The ETag reflects changes only to the contents of an object, and not
    its metadata."""

    hash: Optional[str] = Field(default=UNSET, alias="Hash")
    """Hash of the threat detected in this finding."""

    version_id: Optional[str] = Field(default=UNSET, alias="VersionId")
    """Version ID of the object."""


class S3ObjectDetailDict(TypedDict):
    object_arn: NotRequired[str]
    key: NotRequired[str]
    e_tag: NotRequired[str]
    hash: NotRequired[str]
    version_id: NotRequired[str]
