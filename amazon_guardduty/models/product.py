from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Product(SdkBaseModel):
    name: str = Field(alias="Name")
    """The name of the product."""

    feature: Optional[str] = Field(default=UNSET, alias="Feature")
    """The specific feature within the product that produced the investigation."""


class ProductDict(TypedDict):
    name: str
    feature: NotRequired[str]
