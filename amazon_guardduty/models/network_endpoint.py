from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .autonomous_system import AutonomousSystem, AutonomousSystemDict
from .network_connection import NetworkConnection, NetworkConnectionDict
from .network_geo_location import NetworkGeoLocation, NetworkGeoLocationDict


class NetworkEndpoint(SdkBaseModel):
    id: str = Field(alias="Id")
    """The ID of the network endpoint."""

    ip: Optional[str] = Field(default=UNSET, alias="Ip")
    """The IP address associated with the network endpoint."""

    domain: Optional[str] = Field(default=UNSET, alias="Domain")
    """The domain information for the network endpoint."""

    port: Optional[int] = Field(default=UNSET, alias="Port")
    """The port number associated with the network endpoint."""

    location: Optional[NetworkGeoLocation] = Field(default=UNSET, alias="Location")
    autonomous_system: Optional[AutonomousSystem] = Field(default=UNSET, alias="AutonomousSystem")
    connection: Optional[NetworkConnection] = Field(default=UNSET, alias="Connection")


class NetworkEndpointDict(TypedDict):
    id: str
    ip: NotRequired[str]
    domain: NotRequired[str]
    port: NotRequired[int]
    location: NotRequired[NetworkGeoLocationDict]
    autonomous_system: NotRequired[AutonomousSystemDict]
    connection: NotRequired[NetworkConnectionDict]
