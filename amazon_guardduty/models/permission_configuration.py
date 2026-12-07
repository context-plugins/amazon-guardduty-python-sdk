from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .account_level_permissions import AccountLevelPermissions, AccountLevelPermissionsDict
from .bucket_level_permissions import BucketLevelPermissions, BucketLevelPermissionsDict


class PermissionConfiguration(SdkBaseModel):
    bucket_level_permissions: Optional[BucketLevelPermissions] = Field(default=UNSET, alias="BucketLevelPermissions")
    account_level_permissions: Optional[AccountLevelPermissions] = Field(default=UNSET, alias="AccountLevelPermissions")


class PermissionConfigurationDict(TypedDict):
    bucket_level_permissions: NotRequired[BucketLevelPermissionsDict]
    account_level_permissions: NotRequired[AccountLevelPermissionsDict]
