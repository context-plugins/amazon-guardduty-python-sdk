from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Total(SdkBaseModel):
    amount: Optional[str] = Field(default=UNSET, alias="Amount")
    """The total usage."""

    unit: Optional[str] = Field(default=UNSET, alias="Unit")
    """The currency unit that the amount is given in."""


class TotalDict(TypedDict):
    amount: NotRequired[str]
    unit: NotRequired[str]
