from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .container import Container, ContainerDict
from .volume import Volume, VolumeDict


class KubernetesWorkloadDetails(SdkBaseModel):
    name: Optional[str] = Field(default=UNSET, alias="Name")
    """Kubernetes workload name."""

    type_: Optional[str] = Field(default=UNSET, alias="Type")
    """Kubernetes workload type (e.g. Pod, Deployment, etc.)."""

    uid: Optional[str] = Field(default=UNSET, alias="Uid")
    """Kubernetes workload ID."""

    namespace: Optional[str] = Field(default=UNSET, alias="Namespace")
    """Kubernetes namespace that the workload is part of."""

    host_network: Optional[bool] = Field(default=UNSET, alias="HostNetwork")
    """Whether the hostNetwork flag is enabled for the pods included in the workload."""

    service_account_name: Optional[str] = Field(default=UNSET, alias="ServiceAccountName")
    """The service account name that is associated with a Kubernetes workload."""

    containers: Optional[list[Container]] = Field(default=UNSET, alias="Containers")
    """Containers running as part of the Kubernetes workload."""

    volumes: Optional[list[Volume]] = Field(default=UNSET, alias="Volumes")
    """Volumes used by the Kubernetes workload."""

    host_ipc: Optional[bool] = Field(default=UNSET, alias="HostIPC")
    """Whether the host IPC flag is enabled for the pods in the workload."""

    host_pid: Optional[bool] = Field(default=UNSET, alias="HostPID")
    """Whether the host PID flag is enabled for the pods in the workload."""


class KubernetesWorkloadDetailsDict(TypedDict):
    name: NotRequired[str]
    type_: NotRequired[str]
    uid: NotRequired[str]
    namespace: NotRequired[str]
    host_network: NotRequired[bool]
    service_account_name: NotRequired[str]
    containers: NotRequired[list[ContainerDict]]
    volumes: NotRequired[list[VolumeDict]]
    host_ipc: NotRequired[bool]
    host_pid: NotRequired[bool]
