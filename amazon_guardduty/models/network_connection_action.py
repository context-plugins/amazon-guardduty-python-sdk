from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .local_ip_details import LocalIpDetails, LocalIpDetailsDict
from .local_port_details import LocalPortDetails, LocalPortDetailsDict
from .remote_ip_details import RemoteIpDetails, RemoteIpDetailsDict
from .remote_port_details import RemotePortDetails, RemotePortDetailsDict


class NetworkConnectionAction(SdkBaseModel):
    blocked: Optional[bool] = Field(default=UNSET, alias="Blocked")
    """Indicates whether EC2 blocked the network connection to your instance."""

    connection_direction: Optional[str] = Field(default=UNSET, alias="ConnectionDirection")
    """The network connection direction."""

    local_port_details: Optional[LocalPortDetails] = Field(default=UNSET, alias="LocalPortDetails")
    protocol: Optional[str] = Field(default=UNSET, alias="Protocol")
    """The network connection protocol."""

    local_ip_details: Optional[LocalIpDetails] = Field(default=UNSET, alias="LocalIpDetails")
    local_network_interface: Optional[str] = Field(default=UNSET, alias="LocalNetworkInterface")
    """The EC2 instance's local elastic network interface utilized for the connection."""

    remote_ip_details: Optional[RemoteIpDetails] = Field(default=UNSET, alias="RemoteIpDetails")
    remote_port_details: Optional[RemotePortDetails] = Field(default=UNSET, alias="RemotePortDetails")


class NetworkConnectionActionDict(TypedDict):
    blocked: NotRequired[bool]
    connection_direction: NotRequired[str]
    local_port_details: NotRequired[LocalPortDetailsDict]
    protocol: NotRequired[str]
    local_ip_details: NotRequired[LocalIpDetailsDict]
    local_network_interface: NotRequired[str]
    remote_ip_details: NotRequired[RemoteIpDetailsDict]
    remote_port_details: NotRequired[RemotePortDetailsDict]
