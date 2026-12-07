from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class SeverityStatistics(SdkBaseModel):
    last_generated_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LastGeneratedAt")
    """The timestamp at which a finding type for a specific severity was last generated."""

    severity: Optional[float] = Field(default=UNSET, alias="Severity")
    """The severity level associated with each finding type."""

    total_findings: Optional[int] = Field(default=UNSET, alias="TotalFindings")
    """The total number of findings associated with this severity."""


class SeverityStatisticsDict(TypedDict):
    last_generated_at: NotRequired[RFC3339DateTime]
    severity: NotRequired[float]
    total_findings: NotRequired[int]
