from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class BlockPublicAccess(SdkBaseModel):
    ignore_public_acls: Optional[bool] = Field(default=UNSET, alias="IgnorePublicAcls")
    """Indicates if S3 Block Public Access is set to IgnorePublicAcls."""

    restrict_public_buckets: Optional[bool] = Field(default=UNSET, alias="RestrictPublicBuckets")
    """Indicates if S3 Block Public Access is set to RestrictPublicBuckets."""

    block_public_acls: Optional[bool] = Field(default=UNSET, alias="BlockPublicAcls")
    """Indicates if S3 Block Public Access is set to BlockPublicAcls."""

    block_public_policy: Optional[bool] = Field(default=UNSET, alias="BlockPublicPolicy")
    """Indicates if S3 Block Public Access is set to BlockPublicPolicy."""


class BlockPublicAccessDict(TypedDict):
    ignore_public_acls: NotRequired[bool]
    restrict_public_buckets: NotRequired[bool]
    block_public_acls: NotRequired[bool]
    block_public_policy: NotRequired[bool]
