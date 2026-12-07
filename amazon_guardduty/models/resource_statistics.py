from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class ResourceStatistics(SdkBaseModel):
    account_id: Optional[str] = Field(default=UNSET, alias="AccountId")
    """The ID of the Amazon Web Services account."""

    last_generated_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LastGeneratedAt")
    """The timestamp at which the statistics for this resource was last generated."""

    resource_id: Optional[str] = Field(default=UNSET, alias="ResourceId")
    """ID associated with each resource. The following list provides the mapping of the resource type and resource ID.
    Mapping of resource and resource ID AccessKey - resource.accessKeyDetails.accessKeyId Container -
    resource.containerDetails.id ECSCluster - resource.ecsClusterDetails.name EKSCluster -
    resource.eksClusterDetails.name Instance - resource.instanceDetails.instanceId KubernetesCluster -
    resource.kubernetesDetails.kubernetesWorkloadDetails.name Lambda - resource.lambdaDetails.functionName RDSDBInstance
    - resource.rdsDbInstanceDetails.dbInstanceIdentifier S3Bucket - resource.s3BucketDetail"""

    resource_type: Optional[str] = Field(default=UNSET, alias="ResourceType")
    """The type of resource."""

    total_findings: Optional[int] = Field(default=UNSET, alias="TotalFindings")
    """The total number of findings associated with this resource."""


class ResourceStatisticsDict(TypedDict):
    account_id: NotRequired[str]
    last_generated_at: NotRequired[RFC3339DateTime]
    resource_id: NotRequired[str]
    resource_type: NotRequired[str]
    total_findings: NotRequired[int]
