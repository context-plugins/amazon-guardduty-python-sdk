from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.name_organization_feature_statistics import NameOrganizationFeatureStatisticsOrStr
from .organization_feature_statistics_additional_configuration import (
    OrganizationFeatureStatisticsAdditionalConfiguration,
    OrganizationFeatureStatisticsAdditionalConfigurationDict,
)


class OrganizationFeatureStatistics(SdkBaseModel):
    name: Optional[NameOrganizationFeatureStatisticsOrStr] = Field(default=UNSET, alias="Name")
    """Name of the feature."""

    enabled_accounts_count: Optional[int] = Field(default=UNSET, alias="EnabledAccountsCount")
    """Total number of accounts that have enabled a specific feature."""

    additional_configuration: Optional[list[OrganizationFeatureStatisticsAdditionalConfiguration]] = Field(
        default=UNSET, alias="AdditionalConfiguration"
    )
    """Name of the additional configuration."""


class OrganizationFeatureStatisticsDict(TypedDict):
    name: NotRequired[NameOrganizationFeatureStatisticsOrStr]
    enabled_accounts_count: NotRequired[int]
    additional_configuration: NotRequired[list[OrganizationFeatureStatisticsAdditionalConfigurationDict]]
