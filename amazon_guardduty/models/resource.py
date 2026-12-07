from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .access_key_details import AccessKeyDetails, AccessKeyDetailsDict
from .bedrock_guardrail_details import BedrockGuardrailDetails, BedrockGuardrailDetailsDict
from .container import Container, ContainerDict
from .ebs_snapshot_details import EbsSnapshotDetails, EbsSnapshotDetailsDict
from .ebs_volume_details import EbsVolumeDetails, EbsVolumeDetailsDict
from .ec2_image_details import Ec2ImageDetails, Ec2ImageDetailsDict
from .ecs_cluster_details import EcsClusterDetails, EcsClusterDetailsDict
from .eks_cluster_details import EksClusterDetails, EksClusterDetailsDict
from .instance_details import InstanceDetails, InstanceDetailsDict
from .kubernetes_details import KubernetesDetails, KubernetesDetailsDict
from .lambda_details import LambdaDetails, LambdaDetailsDict
from .model_detail import ModelDetail, ModelDetailDict
from .rds_db_instance_details import RdsDbInstanceDetails, RdsDbInstanceDetailsDict
from .rds_db_user_details import RdsDbUserDetails, RdsDbUserDetailsDict
from .rds_limitless_db_details import RdsLimitlessDbDetails, RdsLimitlessDbDetailsDict
from .recovery_point_details import RecoveryPointDetails, RecoveryPointDetailsDict
from .s3_bucket_detail import S3BucketDetail, S3BucketDetailDict


class Resource(SdkBaseModel):
    access_key_details: Optional[AccessKeyDetails] = Field(default=UNSET, alias="AccessKeyDetails")
    s3_bucket_details: Optional[list[S3BucketDetail]] = Field(default=UNSET, alias="S3BucketDetails")
    """Contains information on the S3 bucket."""

    instance_details: Optional[InstanceDetails] = Field(default=UNSET, alias="InstanceDetails")
    eks_cluster_details: Optional[EksClusterDetails] = Field(default=UNSET, alias="EksClusterDetails")
    kubernetes_details: Optional[KubernetesDetails] = Field(default=UNSET, alias="KubernetesDetails")
    resource_type: Optional[str] = Field(default=UNSET, alias="ResourceType")
    """The type of Amazon Web Services resource."""

    ebs_volume_details: Optional[EbsVolumeDetails] = Field(default=UNSET, alias="EbsVolumeDetails")
    ecs_cluster_details: Optional[EcsClusterDetails] = Field(default=UNSET, alias="EcsClusterDetails")
    container_details: Optional[Container] = Field(default=UNSET, alias="ContainerDetails")
    lambda_details: Optional[LambdaDetails] = Field(default=UNSET, alias="LambdaDetails")
    rds_db_instance_details: Optional[RdsDbInstanceDetails] = Field(default=UNSET, alias="RdsDbInstanceDetails")
    rds_limitless_db_details: Optional[RdsLimitlessDbDetails] = Field(default=UNSET, alias="RdsLimitlessDbDetails")
    rds_db_user_details: Optional[RdsDbUserDetails] = Field(default=UNSET, alias="RdsDbUserDetails")
    ebs_snapshot_details: Optional[EbsSnapshotDetails] = Field(default=UNSET, alias="EbsSnapshotDetails")
    ec2_image_details: Optional[Ec2ImageDetails] = Field(default=UNSET, alias="Ec2ImageDetails")
    recovery_point_details: Optional[RecoveryPointDetails] = Field(default=UNSET, alias="RecoveryPointDetails")
    bedrock_guardrail_details: Optional[BedrockGuardrailDetails] = Field(default=UNSET, alias="BedrockGuardrailDetails")
    model_details: Optional[list[ModelDetail]] = Field(default=UNSET, alias="ModelDetails")
    """Contains information about the AI models involved in a finding."""


class ResourceDict(TypedDict):
    access_key_details: NotRequired[AccessKeyDetailsDict]
    s3_bucket_details: NotRequired[list[S3BucketDetailDict]]
    instance_details: NotRequired[InstanceDetailsDict]
    eks_cluster_details: NotRequired[EksClusterDetailsDict]
    kubernetes_details: NotRequired[KubernetesDetailsDict]
    resource_type: NotRequired[str]
    ebs_volume_details: NotRequired[EbsVolumeDetailsDict]
    ecs_cluster_details: NotRequired[EcsClusterDetailsDict]
    container_details: NotRequired[ContainerDict]
    lambda_details: NotRequired[LambdaDetailsDict]
    rds_db_instance_details: NotRequired[RdsDbInstanceDetailsDict]
    rds_limitless_db_details: NotRequired[RdsLimitlessDbDetailsDict]
    rds_db_user_details: NotRequired[RdsDbUserDetailsDict]
    ebs_snapshot_details: NotRequired[EbsSnapshotDetailsDict]
    ec2_image_details: NotRequired[Ec2ImageDetailsDict]
    recovery_point_details: NotRequired[RecoveryPointDetailsDict]
    bedrock_guardrail_details: NotRequired[BedrockGuardrailDetailsDict]
    model_details: NotRequired[list[ModelDetailDict]]
