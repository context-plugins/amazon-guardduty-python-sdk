from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class ScanConfigurationContinuousScanDetails(SdkBaseModel):
    start_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="StartTime")
    """The timestamp representing the start of the time range that was scanned."""

    end_time: RFC3339DateTime = Field(alias="EndTime")
    """The timestamp representing the end of the time range that was scanned."""


class ScanConfigurationContinuousScanDetailsDict(TypedDict):
    start_time: NotRequired[RFC3339DateTime]
    end_time: RFC3339DateTime
