from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .process_details import ProcessDetails, ProcessDetailsDict


class RuntimeContext(SdkBaseModel):
    modifying_process: Optional[ProcessDetails] = Field(default=UNSET, alias="ModifyingProcess")
    modified_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="ModifiedAt")
    """The timestamp at which the process modified the current process. The timestamp is in UTC date string format."""

    script_path: Optional[str] = Field(default=UNSET, alias="ScriptPath")
    """The path to the script that was executed."""

    library_path: Optional[str] = Field(default=UNSET, alias="LibraryPath")
    """The path to the new library that was loaded."""

    ld_preload_value: Optional[str] = Field(default=UNSET, alias="LdPreloadValue")
    """The value of the LD_PRELOAD environment variable."""

    socket_path: Optional[str] = Field(default=UNSET, alias="SocketPath")
    """The path to the docket socket that was accessed."""

    runc_binary_path: Optional[str] = Field(default=UNSET, alias="RuncBinaryPath")
    """The path to the leveraged runc implementation."""

    release_agent_path: Optional[str] = Field(default=UNSET, alias="ReleaseAgentPath")
    """The path in the container that modified the release agent file."""

    mount_source: Optional[str] = Field(default=UNSET, alias="MountSource")
    """The path on the host that is mounted by the container."""

    mount_target: Optional[str] = Field(default=UNSET, alias="MountTarget")
    """The path in the container that is mapped to the host directory."""

    file_system_type: Optional[str] = Field(default=UNSET, alias="FileSystemType")
    """Represents the type of mounted fileSystem."""

    flags: Optional[list[str]] = Field(default=UNSET, alias="Flags")
    """Represents options that control the behavior of a runtime operation or action. For example, a filesystem mount
    operation may contain a read-only flag."""

    module_name: Optional[str] = Field(default=UNSET, alias="ModuleName")
    """The name of the module loaded into the kernel."""

    module_file_path: Optional[str] = Field(default=UNSET, alias="ModuleFilePath")
    """The path to the module loaded into the kernel."""

    module_sha256: Optional[str] = Field(default=UNSET, alias="ModuleSha256")
    """The SHA256 hash of the module."""

    shell_history_file_path: Optional[str] = Field(default=UNSET, alias="ShellHistoryFilePath")
    """The path to the modified shell history file."""

    target_process: Optional[ProcessDetails] = Field(default=UNSET, alias="TargetProcess")
    address_family: Optional[str] = Field(default=UNSET, alias="AddressFamily")
    """Represents the communication protocol associated with the address. For example, the address family AF_INET is
    used for IP version of 4 protocol."""

    iana_protocol_number: Optional[int] = Field(default=UNSET, alias="IanaProtocolNumber")
    """Specifies a particular protocol within the address family. Usually there is a single protocol in address
    families. For example, the address family AF_INET only has the IP protocol."""

    memory_regions: Optional[list[str]] = Field(default=UNSET, alias="MemoryRegions")
    """Specifies the Region of a process's address space such as stack and heap."""

    tool_name: Optional[str] = Field(default=UNSET, alias="ToolName")
    """Name of the potentially suspicious tool."""

    tool_category: Optional[str] = Field(default=UNSET, alias="ToolCategory")
    """Category that the tool belongs to. Some of the examples are Backdoor Tool, Pentest Tool, Network Scanner, and
    Network Sniffer."""

    service_name: Optional[str] = Field(default=UNSET, alias="ServiceName")
    """Name of the security service that has been potentially disabled."""

    command_line_example: Optional[str] = Field(default=UNSET, alias="CommandLineExample")
    """Example of the command line involved in the suspicious activity."""

    threat_file_path: Optional[str] = Field(default=UNSET, alias="ThreatFilePath")
    """The suspicious file path for which the threat intelligence details were found."""

    file_operation: Optional[str] = Field(default=UNSET, alias="FileOperation")
    """Represents the type of file operation that triggered the finding, such as Write, Delete, Rename, Link, or
    Symlink."""

    file_path: Optional[str] = Field(default=UNSET, alias="FilePath")
    """The path of the sensitive file that was modified. Modification includes write, delete, rename, link, or symlink
    operations. This field is indexed for filtering."""

    related_file_paths: Optional[list[str]] = Field(default=UNSET, alias="RelatedFilePaths")
    """All file paths modified by the same process that triggered the finding, up to a maximum of 25 paths."""


class RuntimeContextDict(TypedDict):
    modifying_process: NotRequired[ProcessDetailsDict]
    modified_at: NotRequired[RFC3339DateTime]
    script_path: NotRequired[str]
    library_path: NotRequired[str]
    ld_preload_value: NotRequired[str]
    socket_path: NotRequired[str]
    runc_binary_path: NotRequired[str]
    release_agent_path: NotRequired[str]
    mount_source: NotRequired[str]
    mount_target: NotRequired[str]
    file_system_type: NotRequired[str]
    flags: NotRequired[list[str]]
    module_name: NotRequired[str]
    module_file_path: NotRequired[str]
    module_sha256: NotRequired[str]
    shell_history_file_path: NotRequired[str]
    target_process: NotRequired[ProcessDetailsDict]
    address_family: NotRequired[str]
    iana_protocol_number: NotRequired[int]
    memory_regions: NotRequired[list[str]]
    tool_name: NotRequired[str]
    tool_category: NotRequired[str]
    service_name: NotRequired[str]
    command_line_example: NotRequired[str]
    threat_file_path: NotRequired[str]
    file_operation: NotRequired[str]
    file_path: NotRequired[str]
    related_file_paths: NotRequired[list[str]]
