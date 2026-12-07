from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .detection_rule_runtime_platforms import DetectionRuleRuntimePlatforms, DetectionRuleRuntimePlatformsDict


class DetectionRuleRuntimeMonitoringDetails(SdkBaseModel):
    platforms: Optional[DetectionRuleRuntimePlatforms] = Field(default=UNSET, alias="Platforms")


class DetectionRuleRuntimeMonitoringDetailsDict(TypedDict):
    platforms: NotRequired[DetectionRuleRuntimePlatformsDict]
