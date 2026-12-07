from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .container_instance_details import ContainerInstanceDetails, ContainerInstanceDetailsDict
from .fargate_details import FargateDetails, FargateDetailsDict


class CoverageEcsClusterDetails(SdkBaseModel):
    cluster_name: Optional[str] = Field(default=UNSET, alias="ClusterName")
    """The name of the Amazon ECS cluster."""

    fargate_details: Optional[FargateDetails] = Field(default=UNSET, alias="FargateDetails")
    container_instance_details: Optional[ContainerInstanceDetails] = Field(
        default=UNSET, alias="ContainerInstanceDetails"
    )


class CoverageEcsClusterDetailsDict(TypedDict):
    cluster_name: NotRequired[str]
    fargate_details: NotRequired[FargateDetailsDict]
    container_instance_details: NotRequired[ContainerInstanceDetailsDict]
