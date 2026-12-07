from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .detection_rule_org_configuration import DetectionRuleOrgConfiguration, DetectionRuleOrgConfigurationDict


class GetCustomDetectionRuleOrgConfigurationResponse(SdkBaseModel):
    configuration: DetectionRuleOrgConfiguration = Field(alias="Configuration")


class GetCustomDetectionRuleOrgConfigurationResponseDict(TypedDict):
    configuration: DetectionRuleOrgConfigurationDict
