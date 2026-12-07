from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DetectionRuleEcsFargateRequirements(SdkBaseModel):
    min_agent_version: Optional[str] = Field(default=UNSET, alias="MinAgentVersion")
    """The minimum GuardDuty agent version required to run the rule on Amazon ECS with the Fargate launch type."""


class DetectionRuleEcsFargateRequirementsDict(TypedDict):
    min_agent_version: NotRequired[str]
