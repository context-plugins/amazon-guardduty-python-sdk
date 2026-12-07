from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class UpdateFilterResponse(SdkBaseModel):
    name: str = Field(alias="Name")
    """The name of the filter."""


class UpdateFilterResponseDict(TypedDict):
    name: str
