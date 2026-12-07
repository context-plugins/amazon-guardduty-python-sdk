from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ThreatsDetectedItemCount(SdkBaseModel):
    files: Optional[int] = Field(default=UNSET, alias="Files")
    """Total number of infected files."""


class ThreatsDetectedItemCountDict(TypedDict):
    files: NotRequired[int]
