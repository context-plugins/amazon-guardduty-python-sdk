from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AgentDetails(SdkBaseModel):
    version: Optional[str] = Field(default=UNSET, alias="Version")
    """Version of the installed GuardDuty security agent."""


class AgentDetailsDict(TypedDict):
    version: NotRequired[str]
