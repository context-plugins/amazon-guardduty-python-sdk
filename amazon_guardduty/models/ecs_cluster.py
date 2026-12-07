from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status_ecs_cluster import StatusEcsClusterOrStr


class EcsCluster(SdkBaseModel):
    status: Optional[StatusEcsClusterOrStr] = Field(default=UNSET, alias="Status")
    """The current status of the Amazon ECS cluster."""

    ec2_instance_uids: Optional[list[str]] = Field(default=UNSET, alias="Ec2InstanceUids")
    """A list of unique identifiers for the Amazon EC2 instances that serve as container instances in the Amazon ECS
    cluster."""


class EcsClusterDict(TypedDict):
    status: NotRequired[StatusEcsClusterOrStr]
    ec2_instance_uids: NotRequired[list[str]]
