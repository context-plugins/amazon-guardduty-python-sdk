from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.name_eksaddonmanagement import NameEksaddonmanagementOrStr
from .enums.status_variant_hrinmn import StatusVariantHrinmnOrStr


class DetectorAdditionalConfiguration(SdkBaseModel):
    name: Optional[NameEksaddonmanagementOrStr] = Field(default=UNSET, alias="Name")
    """Name of the additional configuration."""

    status: Optional[StatusVariantHrinmnOrStr] = Field(default=UNSET, alias="Status")
    """Status of the additional configuration."""


class DetectorAdditionalConfigurationDict(TypedDict):
    name: NotRequired[NameEksaddonmanagementOrStr]
    status: NotRequired[StatusVariantHrinmnOrStr]
