from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.data_source_usage_criteria import DataSourceUsageCriteriaOrStr
from .enums.feature_usage_criteria import FeatureUsageCriteriaOrStr


class UsageCriteria(SdkBaseModel):
    account_ids: Optional[list[str]] = Field(default=UNSET, alias="AccountIds")
    """The account IDs to aggregate usage statistics from."""

    data_sources: Optional[list[DataSourceUsageCriteriaOrStr]] = Field(default=UNSET, alias="DataSources")
    """The data sources to aggregate usage statistics from."""

    resources: Optional[list[str]] = Field(default=UNSET, alias="Resources")
    """The resources to aggregate usage statistics from. Only accepts exact resource names."""

    features: Optional[list[FeatureUsageCriteriaOrStr]] = Field(default=UNSET, alias="Features")
    """The features to aggregate usage statistics from."""


class UsageCriteriaDict(TypedDict):
    account_ids: NotRequired[list[str]]
    data_sources: NotRequired[list[DataSourceUsageCriteriaOrStr]]
    resources: NotRequired[list[str]]
    features: NotRequired[list[FeatureUsageCriteriaOrStr]]
