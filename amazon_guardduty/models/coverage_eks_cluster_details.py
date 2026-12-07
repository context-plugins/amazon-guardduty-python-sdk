from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .addon_details import AddonDetails, AddonDetailsDict
from .enums.management_type_coverage_eks_cluster_details import ManagementTypeCoverageEksClusterDetailsOrStr


class CoverageEksClusterDetails(SdkBaseModel):
    cluster_name: Optional[str] = Field(default=UNSET, alias="ClusterName")
    """Name of the EKS cluster."""

    covered_nodes: Optional[int] = Field(default=UNSET, alias="CoveredNodes")
    """Represents the nodes within the EKS cluster that have a HEALTHY coverage status."""

    compatible_nodes: Optional[int] = Field(default=UNSET, alias="CompatibleNodes")
    """Represents all the nodes within the EKS cluster in your account."""

    addon_details: Optional[AddonDetails] = Field(default=UNSET, alias="AddonDetails")
    management_type: Optional[ManagementTypeCoverageEksClusterDetailsOrStr] = Field(
        default=UNSET, alias="ManagementType"
    )
    """Indicates how the Amazon EKS add-on GuardDuty agent is managed for this EKS cluster. AUTO_MANAGED indicates
    GuardDuty deploys and manages updates for this resource. MANUAL indicates that you are responsible to deploy,
    update, and manage the Amazon EKS add-on GuardDuty agent for this resource."""


class CoverageEksClusterDetailsDict(TypedDict):
    cluster_name: NotRequired[str]
    covered_nodes: NotRequired[int]
    compatible_nodes: NotRequired[int]
    addon_details: NotRequired[AddonDetailsDict]
    management_type: NotRequired[ManagementTypeCoverageEksClusterDetailsOrStr]
