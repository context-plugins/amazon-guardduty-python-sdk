from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .rule_detail import RuleDetail, RuleDetailDict


class GetCustomDetectionRuleResponse(SdkBaseModel):
    rule: RuleDetail = Field(alias="Rule")


class GetCustomDetectionRuleResponseDict(TypedDict):
    rule: RuleDetailDict
