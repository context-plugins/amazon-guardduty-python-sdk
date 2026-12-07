from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.confidence_investigation_summary import ConfidenceInvestigationSummaryOrStr
from .enums.risk_level_investigation_summary import RiskLevelInvestigationSummaryOrStr
from .enums.status_investigation_summary import StatusInvestigationSummaryOrStr


class InvestigationSummary(SdkBaseModel):
    investigation_id: Optional[str] = Field(default=UNSET, alias="InvestigationId")
    """The unique identifier of the investigation."""

    status: Optional[StatusInvestigationSummaryOrStr] = Field(default=UNSET, alias="Status")
    """The current status of the investigation."""

    trigger_prompt: Optional[str] = Field(default=UNSET, alias="TriggerPrompt")
    """The natural-language prompt that initiated this investigation."""

    risk_level: Optional[RiskLevelInvestigationSummaryOrStr] = Field(default=UNSET, alias="RiskLevel")
    """The assessed risk level of the investigated threat."""

    confidence: Optional[ConfidenceInvestigationSummaryOrStr] = Field(default=UNSET, alias="Confidence")
    """The confidence level of the investigation's assessment."""

    title: Optional[str] = Field(default=UNSET, alias="Title")
    """A short title summarizing the investigation."""

    account_id: Optional[str] = Field(default=UNSET, alias="AccountId")
    """The Amazon Web Services account ID associated with the investigation."""

    start_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="StartTime")
    """The timestamp at which the investigation started."""

    end_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="EndTime")
    """The timestamp at which the investigation completed."""


class InvestigationSummaryDict(TypedDict):
    investigation_id: NotRequired[str]
    status: NotRequired[StatusInvestigationSummaryOrStr]
    trigger_prompt: NotRequired[str]
    risk_level: NotRequired[RiskLevelInvestigationSummaryOrStr]
    confidence: NotRequired[ConfidenceInvestigationSummaryOrStr]
    title: NotRequired[str]
    account_id: NotRequired[str]
    start_time: NotRequired[RFC3339DateTime]
    end_time: NotRequired[RFC3339DateTime]
