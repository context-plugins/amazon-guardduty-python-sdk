from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.management_type_fargate_details import ManagementTypeFargateDetailsOrStr


class FargateDetails(SdkBaseModel):
    issues: Optional[list[str]] = Field(default=UNSET, alias="Issues")
    """Runtime coverage issues identified for the resource running on Amazon Web Services Fargate."""

    management_type: Optional[ManagementTypeFargateDetailsOrStr] = Field(default=UNSET, alias="ManagementType")
    """Indicates how the GuardDuty security agent is managed for this resource. AUTO_MANAGED indicates that GuardDuty
    deploys and manages updates for this resource. DISABLED indicates that the deployment of the GuardDuty security
    agent is disabled for this resource. The MANUAL status doesn't apply to the Amazon Web Services Fargate (Amazon ECS
    only) woprkloads."""


class FargateDetailsDict(TypedDict):
    issues: NotRequired[list[str]]
    management_type: NotRequired[ManagementTypeFargateDetailsOrStr]
