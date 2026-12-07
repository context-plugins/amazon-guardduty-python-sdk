from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .api_call import ApiCall, ApiCallDict


class Activity(SdkBaseModel):
    type_: Literal["API_CALL"] = Field(default="API_CALL", alias="Type")
    """The type of the observed activity."""

    api: Optional[ApiCall] = Field(default=UNSET, alias="Api")


class ActivityDict(TypedDict):
    type_: Literal["API_CALL"]
    api: NotRequired[ApiCallDict]
