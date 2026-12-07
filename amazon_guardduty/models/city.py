from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class City(SdkBaseModel):
    city_name: Optional[str] = Field(default=UNSET, alias="CityName")
    """The city name of the remote IP address."""


class CityDict(TypedDict):
    city_name: NotRequired[str]
