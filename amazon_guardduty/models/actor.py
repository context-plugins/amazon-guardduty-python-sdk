from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .actor_process import ActorProcess, ActorProcessDict
from .session import Session, SessionDict
from .user import User, UserDict


class Actor(SdkBaseModel):
    id: str = Field(alias="Id")
    """ID of the threat actor."""

    user: Optional[User] = Field(default=UNSET, alias="User")
    session: Optional[Session] = Field(default=UNSET, alias="Session")
    process: Optional[ActorProcess] = Field(default=UNSET, alias="Process")


class ActorDict(TypedDict):
    id: str
    user: NotRequired[UserDict]
    session: NotRequired[SessionDict]
    process: NotRequired[ActorProcessDict]
