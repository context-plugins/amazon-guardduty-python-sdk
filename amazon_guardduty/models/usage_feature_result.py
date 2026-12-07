from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.feature_usage_feature_result import FeatureUsageFeatureResultOrStr
from .total import Total, TotalDict


class UsageFeatureResult(SdkBaseModel):
    feature: Optional[FeatureUsageFeatureResultOrStr] = Field(default=UNSET, alias="Feature")
    """The feature that generated the usage cost."""

    total: Optional[Total] = Field(default=UNSET, alias="Total")


class UsageFeatureResultDict(TypedDict):
    feature: NotRequired[FeatureUsageFeatureResultOrStr]
    total: NotRequired[TotalDict]
