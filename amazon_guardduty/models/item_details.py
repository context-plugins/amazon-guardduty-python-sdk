from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .additional_info import AdditionalInfo, AdditionalInfoDict


class ItemDetails(SdkBaseModel):
    resource_arn: Optional[str] = Field(default=UNSET, alias="ResourceArn")
    """Amazon Resource Name (ARN) of the resource where the threat was detected."""

    item_path: Optional[str] = Field(default=UNSET, alias="ItemPath")
    """The path where the threat was detected."""

    hash: Optional[str] = Field(default=UNSET, alias="Hash")
    """The hash value of the infected item."""

    additional_info: Optional[AdditionalInfo] = Field(default=UNSET, alias="AdditionalInfo")


class ItemDetailsDict(TypedDict):
    resource_arn: NotRequired[str]
    item_path: NotRequired[str]
    hash: NotRequired[str]
    additional_info: NotRequired[AdditionalInfoDict]
