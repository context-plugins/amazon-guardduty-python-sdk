from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .organization_feature_statistics import OrganizationFeatureStatistics, OrganizationFeatureStatisticsDict


class OrganizationStatistics(SdkBaseModel):
    total_accounts_count: Optional[int] = Field(default=UNSET, alias="TotalAccountsCount")
    """Total number of accounts in your Amazon Web Services organization."""

    member_accounts_count: Optional[int] = Field(default=UNSET, alias="MemberAccountsCount")
    """Total number of accounts in your Amazon Web Services organization that are associated with GuardDuty."""

    active_accounts_count: Optional[int] = Field(default=UNSET, alias="ActiveAccountsCount")
    """Total number of active accounts in your Amazon Web Services organization that are associated with GuardDuty."""

    enabled_accounts_count: Optional[int] = Field(default=UNSET, alias="EnabledAccountsCount")
    """Total number of accounts that have enabled GuardDuty."""

    count_by_feature: Optional[list[OrganizationFeatureStatistics]] = Field(default=UNSET, alias="CountByFeature")
    """Retrieves the coverage statistics for each feature."""


class OrganizationStatisticsDict(TypedDict):
    total_accounts_count: NotRequired[int]
    member_accounts_count: NotRequired[int]
    active_accounts_count: NotRequired[int]
    enabled_accounts_count: NotRequired[int]
    count_by_feature: NotRequired[list[OrganizationFeatureStatisticsDict]]
