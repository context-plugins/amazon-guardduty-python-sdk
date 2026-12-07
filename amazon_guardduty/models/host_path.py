from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class HostPath(SdkBaseModel):
    path: Optional[str] = Field(default=UNSET, alias="Path")
    """Path of the file or directory on the host that the volume maps to."""


class HostPathDict(TypedDict):
    path: NotRequired[str]
