from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GeoLocation(SdkBaseModel):
    lat: Optional[float] = Field(default=UNSET, alias="Lat")
    """The latitude information of the remote IP address."""

    lon: Optional[float] = Field(default=UNSET, alias="Lon")
    """The longitude information of the remote IP address."""


class GeoLocationDict(TypedDict):
    lat: NotRequired[float]
    lon: NotRequired[float]
