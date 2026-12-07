from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .coverage_ec2_instance_details import CoverageEc2InstanceDetails, CoverageEc2InstanceDetailsDict
from .coverage_ecs_cluster_details import CoverageEcsClusterDetails, CoverageEcsClusterDetailsDict
from .coverage_eks_cluster_details import CoverageEksClusterDetails, CoverageEksClusterDetailsDict
from .enums.resource_type import ResourceTypeOrStr


class CoverageResourceDetails(SdkBaseModel):
    eks_cluster_details: Optional[CoverageEksClusterDetails] = Field(default=UNSET, alias="EksClusterDetails")
    ecs_cluster_details: Optional[CoverageEcsClusterDetails] = Field(default=UNSET, alias="EcsClusterDetails")
    ec2_instance_details: Optional[CoverageEc2InstanceDetails] = Field(default=UNSET, alias="Ec2InstanceDetails")
    resource_type: Optional[ResourceTypeOrStr] = Field(default=UNSET, alias="ResourceType")
    """The type of Amazon Web Services resource."""


class CoverageResourceDetailsDict(TypedDict):
    eks_cluster_details: NotRequired[CoverageEksClusterDetailsDict]
    ecs_cluster_details: NotRequired[CoverageEcsClusterDetailsDict]
    ec2_instance_details: NotRequired[CoverageEc2InstanceDetailsDict]
    resource_type: NotRequired[ResourceTypeOrStr]
