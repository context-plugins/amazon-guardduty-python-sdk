from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ProductCode(SdkBaseModel):
    code: Optional[str] = Field(default=UNSET, alias="Code")
    """The product code information."""

    product_type: Optional[str] = Field(default=UNSET, alias="ProductType")
    """The product code type."""


class ProductCodeDict(TypedDict):
    code: NotRequired[str]
    product_type: NotRequired[str]
