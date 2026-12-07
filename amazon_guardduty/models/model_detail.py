from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ModelDetail(SdkBaseModel):
    model_id: Optional[str] = Field(default=UNSET, alias="ModelId")
    """The identifier of the AI model."""


class ModelDetailDict(TypedDict):
    model_id: NotRequired[str]
