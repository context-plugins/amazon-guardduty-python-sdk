from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class HighestSeverityThreatDetails(SdkBaseModel):
    severity: Optional[str] = Field(default=UNSET, alias="Severity")
    """Severity level of the highest severity threat detected."""

    threat_name: Optional[str] = Field(default=UNSET, alias="ThreatName")
    """Threat name of the highest severity threat detected as part of the malware scan."""

    count: Optional[int] = Field(default=UNSET, alias="Count")
    """Total number of infected files with the highest severity threat detected."""


class HighestSeverityThreatDetailsDict(TypedDict):
    severity: NotRequired[str]
    threat_name: NotRequired[str]
    count: NotRequired[int]
