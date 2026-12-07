from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .process_details import ProcessDetails, ProcessDetailsDict
from .runtime_context import RuntimeContext, RuntimeContextDict


class RuntimeDetails(SdkBaseModel):
    process: Optional[ProcessDetails] = Field(default=UNSET, alias="Process")
    context: Optional[RuntimeContext] = Field(default=UNSET, alias="Context")


class RuntimeDetailsDict(TypedDict):
    process: NotRequired[ProcessDetailsDict]
    context: NotRequired[RuntimeContextDict]
