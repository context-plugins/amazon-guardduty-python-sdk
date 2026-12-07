from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .access_key import AccessKey, AccessKeyDict
from .autoscaling_auto_scaling_group import AutoscalingAutoScalingGroup, AutoscalingAutoScalingGroupDict
from .bedrock_guardrail_resource import BedrockGuardrailResource, BedrockGuardrailResourceDict
from .cloudformation_stack import CloudformationStack, CloudformationStackDict
from .container_finding_resource import ContainerFindingResource, ContainerFindingResourceDict
from .ec2_image import Ec2Image, Ec2ImageDict
from .ec2_instance import Ec2Instance, Ec2InstanceDict
from .ec2_launch_template import Ec2LaunchTemplate, Ec2LaunchTemplateDict
from .ec2_network_interface import Ec2NetworkInterface, Ec2NetworkInterfaceDict
from .ec2_vpc import Ec2Vpc, Ec2VpcDict
from .ecs_cluster import EcsCluster, EcsClusterDict
from .ecs_task import EcsTask, EcsTaskDict
from .eks_cluster import EksCluster, EksClusterDict
from .iam_instance_profile_v2 import IamInstanceProfileV2, IamInstanceProfileV2Dict
from .kubernetes_workload import KubernetesWorkload, KubernetesWorkloadDict
from .s3_bucket import S3Bucket, S3BucketDict
from .s3_object import S3Object, S3ObjectDict


class ResourceData(SdkBaseModel):
    s3_bucket: Optional[S3Bucket] = Field(default=UNSET, alias="S3Bucket")
    ec2_instance: Optional[Ec2Instance] = Field(default=UNSET, alias="Ec2Instance")
    access_key: Optional[AccessKey] = Field(default=UNSET, alias="AccessKey")
    ec2_network_interface: Optional[Ec2NetworkInterface] = Field(default=UNSET, alias="Ec2NetworkInterface")
    s3_object: Optional[S3Object] = Field(default=UNSET, alias="S3Object")
    eks_cluster: Optional[EksCluster] = Field(default=UNSET, alias="EksCluster")
    kubernetes_workload: Optional[KubernetesWorkload] = Field(default=UNSET, alias="KubernetesWorkload")
    container: Optional[ContainerFindingResource] = Field(default=UNSET, alias="Container")
    ecs_cluster: Optional[EcsCluster] = Field(default=UNSET, alias="EcsCluster")
    ecs_task: Optional[EcsTask] = Field(default=UNSET, alias="EcsTask")
    iam_instance_profile: Optional[IamInstanceProfileV2] = Field(default=UNSET, alias="IamInstanceProfile")
    autoscaling_auto_scaling_group: Optional[AutoscalingAutoScalingGroup] = Field(
        default=UNSET, alias="AutoscalingAutoScalingGroup"
    )
    ec2_launch_template: Optional[Ec2LaunchTemplate] = Field(default=UNSET, alias="Ec2LaunchTemplate")
    ec2_vpc: Optional[Ec2Vpc] = Field(default=UNSET, alias="Ec2Vpc")
    ec2_image: Optional[Ec2Image] = Field(default=UNSET, alias="Ec2Image")
    cloudformation_stack: Optional[CloudformationStack] = Field(default=UNSET, alias="CloudformationStack")
    bedrock_guardrail: Optional[BedrockGuardrailResource] = Field(default=UNSET, alias="BedrockGuardrail")


class ResourceDataDict(TypedDict):
    s3_bucket: NotRequired[S3BucketDict]
    ec2_instance: NotRequired[Ec2InstanceDict]
    access_key: NotRequired[AccessKeyDict]
    ec2_network_interface: NotRequired[Ec2NetworkInterfaceDict]
    s3_object: NotRequired[S3ObjectDict]
    eks_cluster: NotRequired[EksClusterDict]
    kubernetes_workload: NotRequired[KubernetesWorkloadDict]
    container: NotRequired[ContainerFindingResourceDict]
    ecs_cluster: NotRequired[EcsClusterDict]
    ecs_task: NotRequired[EcsTaskDict]
    iam_instance_profile: NotRequired[IamInstanceProfileV2Dict]
    autoscaling_auto_scaling_group: NotRequired[AutoscalingAutoScalingGroupDict]
    ec2_launch_template: NotRequired[Ec2LaunchTemplateDict]
    ec2_vpc: NotRequired[Ec2VpcDict]
    ec2_image: NotRequired[Ec2ImageDict]
    cloudformation_stack: NotRequired[CloudformationStackDict]
    bedrock_guardrail: NotRequired[BedrockGuardrailResourceDict]
