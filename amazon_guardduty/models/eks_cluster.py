from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.status_eks_cluster import StatusEksClusterOrStr


class EksCluster(SdkBaseModel):
    arn: Optional[str] = Field(default=UNSET, alias="Arn")
    """The Amazon Resource Name (ARN) that uniquely identifies the Amazon EKS cluster involved in the finding."""

    created_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreatedAt")
    """The timestamp indicating when the Amazon EKS cluster was created, in UTC format."""

    status: Optional[StatusEksClusterOrStr] = Field(default=UNSET, alias="Status")
    """The current status of the Amazon EKS cluster."""

    vpc_id: Optional[str] = Field(default=UNSET, alias="VpcId")
    """The ID of the Amazon Virtual Private Cloud (Amazon VPC) associated with the Amazon EKS cluster."""

    ec2_instance_uids: Optional[list[str]] = Field(default=UNSET, alias="Ec2InstanceUids")
    """A list of unique identifiers for the Amazon EC2 instances that serve as worker nodes in the Amazon EKS
    cluster."""


class EksClusterDict(TypedDict):
    arn: NotRequired[str]
    created_at: NotRequired[RFC3339DateTime]
    status: NotRequired[StatusEksClusterOrStr]
    vpc_id: NotRequired[str]
    ec2_instance_uids: NotRequired[list[str]]
