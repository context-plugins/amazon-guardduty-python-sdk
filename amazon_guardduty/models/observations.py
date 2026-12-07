from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Observations(SdkBaseModel):
    text: Optional[list[str]] = Field(default=UNSET, alias="Text")
    """The text that was unusual."""

    number: Optional[list[int]] = Field(default=UNSET, alias="Number")
    """The numeric values that were unusual."""


class ObservationsDict(TypedDict):
    text: NotRequired[list[str]]
    number: NotRequired[list[int]]
