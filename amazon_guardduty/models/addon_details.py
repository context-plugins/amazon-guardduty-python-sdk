from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AddonDetails(SdkBaseModel):
    addon_version: Optional[str] = Field(default=UNSET, alias="AddonVersion")
    """Version of the installed EKS add-on."""

    addon_status: Optional[str] = Field(default=UNSET, alias="AddonStatus")
    """Status of the installed EKS add-on."""


class AddonDetailsDict(TypedDict):
    addon_version: NotRequired[str]
    addon_status: NotRequired[str]
