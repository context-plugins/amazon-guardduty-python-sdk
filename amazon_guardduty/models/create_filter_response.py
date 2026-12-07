from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class CreateFilterResponse(SdkBaseModel):
    name: str = Field(alias="Name")
    """The name of the successfully created filter."""


class CreateFilterResponseDict(TypedDict):
    name: str
