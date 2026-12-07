from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Country(SdkBaseModel):
    country_code: Optional[str] = Field(default=UNSET, alias="CountryCode")
    """The country code of the remote IP address."""

    country_name: Optional[str] = Field(default=UNSET, alias="CountryName")
    """The country name of the remote IP address."""


class CountryDict(TypedDict):
    country_code: NotRequired[str]
    country_name: NotRequired[str]
