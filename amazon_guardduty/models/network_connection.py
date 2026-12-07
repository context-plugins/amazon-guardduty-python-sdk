from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.direction import DirectionOrStr


class NetworkConnection(SdkBaseModel):
    direction: DirectionOrStr = Field(alias="Direction")
    """The direction in which the network traffic is flowing."""


class NetworkConnectionDict(TypedDict):
    direction: DirectionOrStr
