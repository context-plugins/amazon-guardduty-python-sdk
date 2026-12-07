from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class KubernetesResourcesTypes(str, Enum):
    """The types of Kubernetes resources involved in the workload."""

    PODS = "PODS"
    JOBS = "JOBS"
    CRONJOBS = "CRONJOBS"
    DEPLOYMENTS = "DEPLOYMENTS"
    DAEMONSETS = "DAEMONSETS"
    STATEFULSETS = "STATEFULSETS"
    REPLICASETS = "REPLICASETS"
    REPLICATIONCONTROLLERS = "REPLICATIONCONTROLLERS"

    __str__ = str.__str__


KubernetesResourcesTypesOrStr: TypeAlias = Annotated[
    KubernetesResourcesTypes | str, open_enum_validator(KubernetesResourcesTypes)
]
