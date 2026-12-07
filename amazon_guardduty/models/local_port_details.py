from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class LocalPortDetails(SdkBaseModel):
    port: Optional[int] = Field(default=UNSET, alias="Port")
    """The port number of the local connection."""

    port_name: Optional[str] = Field(default=UNSET, alias="PortName")
    """The port name of the local connection."""


class LocalPortDetailsDict(TypedDict):
    port: NotRequired[int]
    port_name: NotRequired[str]
