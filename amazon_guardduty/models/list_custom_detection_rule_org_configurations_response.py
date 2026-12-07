from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .detection_rule_org_configuration_summary import (
    DetectionRuleOrgConfigurationSummary,
    DetectionRuleOrgConfigurationSummaryDict,
)


class ListCustomDetectionRuleOrgConfigurationsResponse(SdkBaseModel):
    configurations: list[DetectionRuleOrgConfigurationSummary] = Field(alias="Configurations")
    """A list of organization configurations for custom detection rules."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """A pagination token to retrieve the next page of results. If this field is empty, there are no additional
    results."""


class ListCustomDetectionRuleOrgConfigurationsResponseDict(TypedDict):
    configurations: list[DetectionRuleOrgConfigurationSummaryDict]
    next_token: NotRequired[str]
