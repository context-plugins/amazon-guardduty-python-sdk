from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .permission_configuration import PermissionConfiguration, PermissionConfigurationDict


class PublicAccess(SdkBaseModel):
    permission_configuration: Optional[PermissionConfiguration] = Field(default=UNSET, alias="PermissionConfiguration")
    effective_permission: Optional[str] = Field(default=UNSET, alias="EffectivePermission")
    """Describes the effective permission on this bucket after factoring all attached policies."""


class PublicAccessDict(TypedDict):
    permission_configuration: NotRequired[PermissionConfigurationDict]
    effective_permission: NotRequired[str]
