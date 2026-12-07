from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .cloud_details import CloudDetails, CloudDetailsDict
from .enums.confidence_amazon_guard_duty_investigation_api import ConfidenceAmazonGuardDutyInvestigationApiOrStr
from .enums.risk_level import RiskLevelOrStr
from .enums.status_amazon_guard_duty_investigation_api import StatusAmazonGuardDutyInvestigationApiOrStr
from .investigation_metadata import InvestigationMetadata, InvestigationMetadataDict


class Investigation(SdkBaseModel):
    investigation_id: str = Field(alias="InvestigationId")
    """The unique identifier of the investigation."""

    status: StatusAmazonGuardDutyInvestigationApiOrStr = Field(alias="Status")
    """The current status of the investigation. Possible values are RUNNING, COMPLETED, and FAILED."""

    trigger_prompt: str = Field(alias="TriggerPrompt")
    """The natural-language prompt that initiated this investigation."""

    triggered_by: str = Field(alias="TriggeredBy")
    """The account that initiated the investigation."""

    metadata: Optional[InvestigationMetadata] = Field(default=UNSET, alias="Metadata")
    cloud: Optional[CloudDetails] = Field(default=UNSET, alias="Cloud")
    risk_level: Optional[RiskLevelOrStr] = Field(default=UNSET, alias="RiskLevel")
    """The assessed risk level of the investigated threat. Possible values are Info, Low, Medium, High, and Critical."""

    risk: Optional[str] = Field(default=UNSET, alias="Risk")
    """A human-readable description of the assessed risk."""

    confidence: Optional[ConfidenceAmazonGuardDutyInvestigationApiOrStr] = Field(default=UNSET, alias="Confidence")
    """The confidence level of the investigation's assessment. Possible values are Unknown, Low, Medium, and High."""

    summary: Optional[str] = Field(default=UNSET, alias="Summary")
    """A structured summary of the investigation findings, including affected resources, threat assessment, and
    recommended remediation steps."""

    start_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="StartTime")
    """The timestamp at which the investigation started."""

    end_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="EndTime")
    """The timestamp at which the investigation completed."""

    error: Optional[str] = Field(default=UNSET, alias="Error")
    """Details about the error if the investigation status is FAILED."""


class InvestigationDict(TypedDict):
    investigation_id: str
    status: StatusAmazonGuardDutyInvestigationApiOrStr
    trigger_prompt: str
    triggered_by: str
    metadata: NotRequired[InvestigationMetadataDict]
    cloud: NotRequired[CloudDetailsDict]
    risk_level: NotRequired[RiskLevelOrStr]
    risk: NotRequired[str]
    confidence: NotRequired[ConfidenceAmazonGuardDutyInvestigationApiOrStr]
    summary: NotRequired[str]
    start_time: NotRequired[RFC3339DateTime]
    end_time: NotRequired[RFC3339DateTime]
    error: NotRequired[str]
