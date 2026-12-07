from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActorProcess(SdkBaseModel):
    name: str = Field(alias="Name")
    """The name of the process as it appears in the system."""

    path: str = Field(alias="Path")
    """The full file path to the process executable on the system."""

    sha256: Optional[str] = Field(default=UNSET, alias="Sha256")
    """The SHA256 hash of the process executable file, which can be used for identification and verification
    purposes."""


class ActorProcessDict(TypedDict):
    name: str
    path: str
    sha256: NotRequired[str]
