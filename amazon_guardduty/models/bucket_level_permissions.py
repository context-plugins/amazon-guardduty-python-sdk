from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .access_control_list import AccessControlList, AccessControlListDict
from .block_public_access import BlockPublicAccess, BlockPublicAccessDict
from .bucket_policy import BucketPolicy, BucketPolicyDict


class BucketLevelPermissions(SdkBaseModel):
    access_control_list: Optional[AccessControlList] = Field(default=UNSET, alias="AccessControlList")
    bucket_policy: Optional[BucketPolicy] = Field(default=UNSET, alias="BucketPolicy")
    block_public_access: Optional[BlockPublicAccess] = Field(default=UNSET, alias="BlockPublicAccess")


class BucketLevelPermissionsDict(TypedDict):
    access_control_list: NotRequired[AccessControlListDict]
    bucket_policy: NotRequired[BucketPolicyDict]
    block_public_access: NotRequired[BlockPublicAccessDict]
