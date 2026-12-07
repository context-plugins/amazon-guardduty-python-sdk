from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .detection_rule_ec2_requirements import DetectionRuleEc2Requirements, DetectionRuleEc2RequirementsDict
from .detection_rule_ecs_fargate_requirements import (
    DetectionRuleEcsFargateRequirements,
    DetectionRuleEcsFargateRequirementsDict,
)
from .detection_rule_eks_requirements import DetectionRuleEksRequirements, DetectionRuleEksRequirementsDict


class DetectionRuleRuntimePlatforms(SdkBaseModel):
    eks: Optional[DetectionRuleEksRequirements] = Field(default=UNSET, alias="Eks")
    ec2: Optional[DetectionRuleEc2Requirements] = Field(default=UNSET, alias="Ec2")
    ecs_fargate: Optional[DetectionRuleEcsFargateRequirements] = Field(default=UNSET, alias="EcsFargate")


class DetectionRuleRuntimePlatformsDict(TypedDict):
    eks: NotRequired[DetectionRuleEksRequirementsDict]
    ec2: NotRequired[DetectionRuleEc2RequirementsDict]
    ecs_fargate: NotRequired[DetectionRuleEcsFargateRequirementsDict]
