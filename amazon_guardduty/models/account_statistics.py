from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class AccountStatistics(SdkBaseModel):
    account_id: Optional[str] = Field(default=UNSET, alias="AccountId")
    """The ID of the Amazon Web Services account."""

    last_generated_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LastGeneratedAt")
    """The timestamp at which the finding for this account was last generated."""

    total_findings: Optional[int] = Field(default=UNSET, alias="TotalFindings")
    """The total number of findings associated with an account."""


class AccountStatisticsDict(TypedDict):
    account_id: NotRequired[str]
    last_generated_at: NotRequired[RFC3339DateTime]
    total_findings: NotRequired[int]
