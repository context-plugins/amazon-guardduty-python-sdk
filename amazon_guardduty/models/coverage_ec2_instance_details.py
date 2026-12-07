from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .agent_details import AgentDetails, AgentDetailsDict
from .enums.management_type import ManagementTypeOrStr


class CoverageEc2InstanceDetails(SdkBaseModel):
    instance_id: Optional[str] = Field(default=UNSET, alias="InstanceId")
    """The Amazon EC2 instance ID."""

    instance_type: Optional[str] = Field(default=UNSET, alias="InstanceType")
    """The instance type of the Amazon EC2 instance."""

    cluster_arn: Optional[str] = Field(default=UNSET, alias="ClusterArn")
    """The cluster ARN of the Amazon ECS cluster running on the Amazon EC2 instance."""

    agent_details: Optional[AgentDetails] = Field(default=UNSET, alias="AgentDetails")
    management_type: Optional[ManagementTypeOrStr] = Field(default=UNSET, alias="ManagementType")
    """Indicates how the GuardDuty security agent is managed for this resource. AUTO_MANAGED indicates that GuardDuty
    deploys and manages updates for this resource. MANUAL indicates that you are responsible to deploy, update, and
    manage the GuardDuty security agent updates for this resource. The DISABLED status doesn't apply to Amazon EC2
    instances and Amazon EKS clusters."""


class CoverageEc2InstanceDetailsDict(TypedDict):
    instance_id: NotRequired[str]
    instance_type: NotRequired[str]
    cluster_arn: NotRequired[str]
    agent_details: NotRequired[AgentDetailsDict]
    management_type: NotRequired[ManagementTypeOrStr]
