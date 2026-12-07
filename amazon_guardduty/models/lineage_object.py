from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class LineageObject(SdkBaseModel):
    start_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="StartTime")
    """The time when the process started. This is in UTC format."""

    namespace_pid: Optional[int] = Field(default=UNSET, alias="NamespacePid")
    """The process ID of the child process."""

    user_id: Optional[int] = Field(default=UNSET, alias="UserId")
    """The user ID of the user that executed the process."""

    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The name of the process."""

    pid: Optional[int] = Field(default=UNSET, alias="Pid")
    """The ID of the process."""

    uuid: Optional[str] = Field(default=UNSET, alias="Uuid")
    """The unique ID assigned to the process by GuardDuty."""

    executable_path: Optional[str] = Field(default=UNSET, alias="ExecutablePath")
    """The absolute path of the process executable file."""

    euid: Optional[int] = Field(default=UNSET, alias="Euid")
    """The effective user ID that was used to execute the process."""

    parent_uuid: Optional[str] = Field(default=UNSET, alias="ParentUuid")
    """The unique ID of the parent process. This ID is assigned to the parent process by GuardDuty."""


class LineageObjectDict(TypedDict):
    start_time: NotRequired[RFC3339DateTime]
    namespace_pid: NotRequired[int]
    user_id: NotRequired[int]
    name: NotRequired[str]
    pid: NotRequired[int]
    uuid: NotRequired[str]
    executable_path: NotRequired[str]
    euid: NotRequired[int]
    parent_uuid: NotRequired[str]
