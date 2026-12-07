from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.managed_by import ManagedByOrStr
from .enums.name_eksaddonmanagement import NameEksaddonmanagementOrStr
from .enums.status_variant_hrinmn import StatusVariantHrinmnOrStr


class DetectorAdditionalConfigurationResult(SdkBaseModel):
    name: Optional[NameEksaddonmanagementOrStr] = Field(default=UNSET, alias="Name")
    """Name of the additional configuration."""

    status: Optional[StatusVariantHrinmnOrStr] = Field(default=UNSET, alias="Status")
    """Status of the additional configuration."""

    updated_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="UpdatedAt")
    """The timestamp at which the additional configuration was last updated. This is in UTC format."""

    managed_by: Optional[ManagedByOrStr] = Field(default=UNSET, alias="ManagedBy")
    """Indicates what manages the additional configuration. A value of GUARDDUTY_POLICY means a GuardDuty policy manages
    the additional configuration."""


class DetectorAdditionalConfigurationResultDict(TypedDict):
    name: NotRequired[NameEksaddonmanagementOrStr]
    status: NotRequired[StatusVariantHrinmnOrStr]
    updated_at: NotRequired[RFC3339DateTime]
    managed_by: NotRequired[ManagedByOrStr]
