from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class NetworkGeoLocation(SdkBaseModel):
    city: str = Field(alias="City")
    """The name of the city."""

    country: str = Field(alias="Country")
    """The name of the country."""

    latitude: float = Field(alias="Latitude")
    """The latitude information of the endpoint location."""

    longitude: float = Field(alias="Longitude")
    """The longitude information of the endpoint location."""


class NetworkGeoLocationDict(TypedDict):
    city: str
    country: str
    latitude: float
    longitude: float
