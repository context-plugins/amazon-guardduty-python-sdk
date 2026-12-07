from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class RemotePortDetails(SdkBaseModel):
    port: Optional[int] = Field(default=UNSET, alias="Port")
    """The port number of the remote connection."""

    port_name: Optional[str] = Field(default=UNSET, alias="PortName")
    """The port name of the remote connection."""


class RemotePortDetailsDict(TypedDict):
    port: NotRequired[int]
    port_name: NotRequired[str]
