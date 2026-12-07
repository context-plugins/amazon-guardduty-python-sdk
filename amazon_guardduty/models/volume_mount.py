from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class VolumeMount(SdkBaseModel):
    name: Optional[str] = Field(default=UNSET, alias="Name")
    """Volume mount name."""

    mount_path: Optional[str] = Field(default=UNSET, alias="MountPath")
    """Volume mount path."""


class VolumeMountDict(TypedDict):
    name: NotRequired[str]
    mount_path: NotRequired[str]
