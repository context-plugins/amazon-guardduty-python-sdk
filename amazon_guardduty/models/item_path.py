from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ItemPath(SdkBaseModel):
    nested_item_path: Optional[str] = Field(default=UNSET, alias="NestedItemPath")
    """The nested item path where the infected file was found."""

    hash: Optional[str] = Field(default=UNSET, alias="Hash")
    """The hash value of the infected resource."""


class ItemPathDict(TypedDict):
    nested_item_path: NotRequired[str]
    hash: NotRequired[str]
