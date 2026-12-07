from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AccessControlList(SdkBaseModel):
    allows_public_read_access: Optional[bool] = Field(default=UNSET, alias="AllowsPublicReadAccess")
    """A value that indicates whether public read access for the bucket is enabled through an Access Control List
    (ACL)."""

    allows_public_write_access: Optional[bool] = Field(default=UNSET, alias="AllowsPublicWriteAccess")
    """A value that indicates whether public write access for the bucket is enabled through an Access Control List
    (ACL)."""


class AccessControlListDict(TypedDict):
    allows_public_read_access: NotRequired[bool]
    allows_public_write_access: NotRequired[bool]
