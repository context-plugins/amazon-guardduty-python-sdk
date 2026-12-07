from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .host_path import HostPath, HostPathDict


class Volume(SdkBaseModel):
    name: Optional[str] = Field(default=UNSET, alias="Name")
    """Volume name."""

    host_path: Optional[HostPath] = Field(default=UNSET, alias="HostPath")


class VolumeDict(TypedDict):
    name: NotRequired[str]
    host_path: NotRequired[HostPathDict]
