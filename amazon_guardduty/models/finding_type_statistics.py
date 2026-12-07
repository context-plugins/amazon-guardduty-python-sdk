from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class FindingTypeStatistics(SdkBaseModel):
    finding_type: Optional[str] = Field(default=UNSET, alias="FindingType")
    """Name of the finding type."""

    last_generated_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LastGeneratedAt")
    """The timestamp at which this finding type was last generated in your environment."""

    total_findings: Optional[int] = Field(default=UNSET, alias="TotalFindings")
    """The total number of findings associated with generated for each distinct finding type."""


class FindingTypeStatisticsDict(TypedDict):
    finding_type: NotRequired[str]
    last_generated_at: NotRequired[RFC3339DateTime]
    total_findings: NotRequired[int]
