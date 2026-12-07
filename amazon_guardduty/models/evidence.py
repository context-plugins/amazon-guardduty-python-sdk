from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .threat_intelligence_detail import ThreatIntelligenceDetail, ThreatIntelligenceDetailDict


class Evidence(SdkBaseModel):
    threat_intelligence_details: Optional[list[ThreatIntelligenceDetail]] = Field(
        default=UNSET, alias="ThreatIntelligenceDetails"
    )
    """A list of threat intelligence details related to the evidence."""


class EvidenceDict(TypedDict):
    threat_intelligence_details: NotRequired[list[ThreatIntelligenceDetailDict]]
