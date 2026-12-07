from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .lineage_object import LineageObject, LineageObjectDict


class ProcessDetails(SdkBaseModel):
    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The name of the process."""

    executable_path: Optional[str] = Field(default=UNSET, alias="ExecutablePath")
    """The absolute path of the process executable file."""

    executable_sha256: Optional[str] = Field(default=UNSET, alias="ExecutableSha256")
    """The SHA256 hash of the process executable."""

    namespace_pid: Optional[int] = Field(default=UNSET, alias="NamespacePid")
    """The ID of the child process."""

    pwd: Optional[str] = Field(default=UNSET, alias="Pwd")
    """The present working directory of the process."""

    pid: Optional[int] = Field(default=UNSET, alias="Pid")
    """The ID of the process."""

    start_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="StartTime")
    """The time when the process started. This is in UTC format."""

    uuid: Optional[str] = Field(default=UNSET, alias="Uuid")
    """The unique ID assigned to the process by GuardDuty."""

    parent_uuid: Optional[str] = Field(default=UNSET, alias="ParentUuid")
    """The unique ID of the parent process. This ID is assigned to the parent process by GuardDuty."""

    user: Optional[str] = Field(default=UNSET, alias="User")
    """The user that executed the process."""

    user_id: Optional[int] = Field(default=UNSET, alias="UserId")
    """The unique ID of the user that executed the process."""

    euid: Optional[int] = Field(default=UNSET, alias="Euid")
    """The effective user ID of the user that executed the process."""

    lineage: Optional[list[LineageObject]] = Field(default=UNSET, alias="Lineage")
    """Information about the process's lineage."""


class ProcessDetailsDict(TypedDict):
    name: NotRequired[str]
    executable_path: NotRequired[str]
    executable_sha256: NotRequired[str]
    namespace_pid: NotRequired[int]
    pwd: NotRequired[str]
    pid: NotRequired[int]
    start_time: NotRequired[RFC3339DateTime]
    uuid: NotRequired[str]
    parent_uuid: NotRequired[str]
    user: NotRequired[str]
    user_id: NotRequired[int]
    euid: NotRequired[int]
    lineage: NotRequired[list[LineageObjectDict]]
