from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.kubernetes_resources_types import KubernetesResourcesTypesOrStr


class KubernetesWorkload(SdkBaseModel):
    container_uids: Optional[list[str]] = Field(default=UNSET, alias="ContainerUids")
    """A list of unique identifiers for the containers that are part of the Kubernetes workload."""

    namespace: Optional[str] = Field(default=UNSET, alias="Namespace")
    """The Kubernetes namespace in which the workload is running, providing logical isolation within the cluster."""

    kubernetes_resources_types: Optional[KubernetesResourcesTypesOrStr] = Field(
        default=UNSET, alias="KubernetesResourcesTypes"
    )
    """The types of Kubernetes resources involved in the workload."""


class KubernetesWorkloadDict(TypedDict):
    container_uids: NotRequired[list[str]]
    namespace: NotRequired[str]
    kubernetes_resources_types: NotRequired[KubernetesResourcesTypesOrStr]
