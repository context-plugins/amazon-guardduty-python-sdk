from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .usage_account_result import UsageAccountResult, UsageAccountResultDict
from .usage_data_source_result import UsageDataSourceResult, UsageDataSourceResultDict
from .usage_feature_result import UsageFeatureResult, UsageFeatureResultDict
from .usage_resource_result import UsageResourceResult, UsageResourceResultDict
from .usage_top_accounts_result import UsageTopAccountsResult, UsageTopAccountsResultDict


class UsageStatistics(SdkBaseModel):
    sum_by_account: Optional[list[UsageAccountResult]] = Field(default=UNSET, alias="SumByAccount")
    """The usage statistic sum organized by account ID."""

    top_accounts_by_feature: Optional[list[UsageTopAccountsResult]] = Field(default=UNSET, alias="TopAccountsByFeature")
    """Lists the top 50 accounts by feature that have generated the most GuardDuty usage, in the order from most to
    least expensive. Currently, this doesn't support RDS_LOGIN_EVENTS."""

    sum_by_data_source: Optional[list[UsageDataSourceResult]] = Field(default=UNSET, alias="SumByDataSource")
    """The usage statistic sum organized by on data source."""

    sum_by_resource: Optional[list[UsageResourceResult]] = Field(default=UNSET, alias="SumByResource")
    """The usage statistic sum organized by resource."""

    top_resources: Optional[list[UsageResourceResult]] = Field(default=UNSET, alias="TopResources")
    """Lists the top 50 resources that have generated the most GuardDuty usage, in order from most to least
    expensive."""

    sum_by_feature: Optional[list[UsageFeatureResult]] = Field(default=UNSET, alias="SumByFeature")
    """The usage statistic sum organized by feature."""


class UsageStatisticsDict(TypedDict):
    sum_by_account: NotRequired[list[UsageAccountResultDict]]
    top_accounts_by_feature: NotRequired[list[UsageTopAccountsResultDict]]
    sum_by_data_source: NotRequired[list[UsageDataSourceResultDict]]
    sum_by_resource: NotRequired[list[UsageResourceResultDict]]
    top_resources: NotRequired[list[UsageResourceResultDict]]
    sum_by_feature: NotRequired[list[UsageFeatureResultDict]]
