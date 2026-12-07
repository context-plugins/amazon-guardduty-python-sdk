from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .kubernetes_user_details import KubernetesUserDetails, KubernetesUserDetailsDict
from .kubernetes_workload_details import KubernetesWorkloadDetails, KubernetesWorkloadDetailsDict


class KubernetesDetails(SdkBaseModel):
    kubernetes_user_details: Optional[KubernetesUserDetails] = Field(default=UNSET, alias="KubernetesUserDetails")
    kubernetes_workload_details: Optional[KubernetesWorkloadDetails] = Field(
        default=UNSET, alias="KubernetesWorkloadDetails"
    )


class KubernetesDetailsDict(TypedDict):
    kubernetes_user_details: NotRequired[KubernetesUserDetailsDict]
    kubernetes_workload_details: NotRequired[KubernetesWorkloadDetailsDict]
