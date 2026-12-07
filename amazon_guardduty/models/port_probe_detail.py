from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .local_ip_details import LocalIpDetails, LocalIpDetailsDict
from .local_port_details import LocalPortDetails, LocalPortDetailsDict
from .remote_ip_details import RemoteIpDetails, RemoteIpDetailsDict


class PortProbeDetail(SdkBaseModel):
    local_port_details: Optional[LocalPortDetails] = Field(default=UNSET, alias="LocalPortDetails")
    local_ip_details: Optional[LocalIpDetails] = Field(default=UNSET, alias="LocalIpDetails")
    remote_ip_details: Optional[RemoteIpDetails] = Field(default=UNSET, alias="RemoteIpDetails")


class PortProbeDetailDict(TypedDict):
    local_port_details: NotRequired[LocalPortDetailsDict]
    local_ip_details: NotRequired[LocalIpDetailsDict]
    remote_ip_details: NotRequired[RemoteIpDetailsDict]
