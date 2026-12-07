from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .product import Product, ProductDict


class InvestigationMetadata(SdkBaseModel):
    version: str = Field(alias="Version")
    """The version of the investigation engine that produced the results."""

    product: Product = Field(alias="Product")


class InvestigationMetadataDict(TypedDict):
    version: str
    product: ProductDict
