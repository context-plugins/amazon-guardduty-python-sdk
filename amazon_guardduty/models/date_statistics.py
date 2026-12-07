from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class DateStatistics(SdkBaseModel):
    date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="Date")
    """The timestamp when the total findings count is observed. For example, Date would look like
    "2024-09-05T17:00:00-07:00" whereas LastGeneratedAt would look like 2024-09-05T17:12:29-07:00"."""

    last_generated_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LastGeneratedAt")
    """The timestamp at which the last finding in the findings count, was generated."""

    severity: Optional[float] = Field(default=UNSET, alias="Severity")
    """The severity of the findings generated on each date."""

    total_findings: Optional[int] = Field(default=UNSET, alias="TotalFindings")
    """The total number of findings that were generated per severity level on each date."""


class DateStatisticsDict(TypedDict):
    date: NotRequired[RFC3339DateTime]
    last_generated_at: NotRequired[RFC3339DateTime]
    severity: NotRequired[float]
    total_findings: NotRequired[int]
