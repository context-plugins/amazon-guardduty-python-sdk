from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.name_organization_feature_statistics_additional_configuration import (
    NameOrganizationFeatureStatisticsAdditionalConfigurationOrStr,
)


class OrganizationFeatureStatisticsAdditionalConfiguration(SdkBaseModel):
    name: Optional[NameOrganizationFeatureStatisticsAdditionalConfigurationOrStr] = Field(default=UNSET, alias="Name")
    """Name of the additional configuration within a feature."""

    enabled_accounts_count: Optional[int] = Field(default=UNSET, alias="EnabledAccountsCount")
    """Total number of accounts that have enabled the additional configuration."""


class OrganizationFeatureStatisticsAdditionalConfigurationDict(TypedDict):
    name: NotRequired[NameOrganizationFeatureStatisticsAdditionalConfigurationOrStr]
    enabled_accounts_count: NotRequired[int]
