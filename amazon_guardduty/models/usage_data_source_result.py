from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.data_source_amazon_guard_duty_detector_api import DataSourceAmazonGuardDutyDetectorApiOrStr
from .total import Total, TotalDict


class UsageDataSourceResult(SdkBaseModel):
    data_source: Optional[DataSourceAmazonGuardDutyDetectorApiOrStr] = Field(default=UNSET, alias="DataSource")
    """The data source type that generated usage."""

    total: Optional[Total] = Field(default=UNSET, alias="Total")


class UsageDataSourceResultDict(TypedDict):
    data_source: NotRequired[DataSourceAmazonGuardDutyDetectorApiOrStr]
    total: NotRequired[TotalDict]
