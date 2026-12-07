from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .block_public_access import BlockPublicAccess, BlockPublicAccessDict


class AccountLevelPermissions(SdkBaseModel):
    block_public_access: Optional[BlockPublicAccess] = Field(default=UNSET, alias="BlockPublicAccess")


class AccountLevelPermissionsDict(TypedDict):
    block_public_access: NotRequired[BlockPublicAccessDict]
