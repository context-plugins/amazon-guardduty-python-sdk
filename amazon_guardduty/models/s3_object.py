from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class S3Object(SdkBaseModel):
    e_tag: Optional[str] = Field(default=UNSET, alias="ETag")
    """The entity tag is a hash of the Amazon S3 object. The ETag reflects changes only to the contents of an object,
    and not its metadata."""

    key: Optional[str] = Field(default=UNSET, alias="Key")
    """The key of the Amazon S3 object."""

    version_id: Optional[str] = Field(default=UNSET, alias="VersionId")
    """The version Id of the Amazon S3 object."""


class S3ObjectDict(TypedDict):
    e_tag: NotRequired[str]
    key: NotRequired[str]
    version_id: NotRequired[str]
