from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class AutonomousSystem(SdkBaseModel):
    name: str = Field(alias="Name")
    """Name associated with the Autonomous System (AS)."""

    number: int = Field(alias="Number")
    """The unique number that identifies the Autonomous System (AS)."""


class AutonomousSystemDict(TypedDict):
    name: str
    number: int
