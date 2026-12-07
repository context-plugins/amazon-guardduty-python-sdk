from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .total import Total, TotalDict


class UsageResourceResult(SdkBaseModel):
    resource: Optional[str] = Field(default=UNSET, alias="Resource")
    """The Amazon Web Services resource that generated usage."""

    total: Optional[Total] = Field(default=UNSET, alias="Total")


class UsageResourceResultDict(TypedDict):
    resource: NotRequired[str]
    total: NotRequired[TotalDict]
