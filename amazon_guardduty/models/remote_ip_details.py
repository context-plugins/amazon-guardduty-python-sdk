from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .city import City, CityDict
from .country import Country, CountryDict
from .geo_location import GeoLocation, GeoLocationDict
from .organization import Organization, OrganizationDict


class RemoteIpDetails(SdkBaseModel):
    city: Optional[City] = Field(default=UNSET, alias="City")
    country: Optional[Country] = Field(default=UNSET, alias="Country")
    geo_location: Optional[GeoLocation] = Field(default=UNSET, alias="GeoLocation")
    ip_address_v4: Optional[str] = Field(default=UNSET, alias="IpAddressV4")
    """The IPv4 remote address of the connection."""

    ip_address_v6: Optional[str] = Field(default=UNSET, alias="IpAddressV6")
    """The IPv6 remote address of the connection."""

    organization: Optional[Organization] = Field(default=UNSET, alias="Organization")


class RemoteIpDetailsDict(TypedDict):
    city: NotRequired[CityDict]
    country: NotRequired[CountryDict]
    geo_location: NotRequired[GeoLocationDict]
    ip_address_v4: NotRequired[str]
    ip_address_v6: NotRequired[str]
    organization: NotRequired[OrganizationDict]
