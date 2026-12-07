from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .data_source_configurations_result import DataSourceConfigurationsResult, DataSourceConfigurationsResultDict
from .member_features_configuration_result import (
    MemberFeaturesConfigurationResult,
    MemberFeaturesConfigurationResultDict,
)


class MemberDataSourceConfiguration(SdkBaseModel):
    account_id: str = Field(alias="AccountId")
    """The account ID for the member account."""

    data_sources: DataSourceConfigurationsResult = Field(alias="DataSources")
    features: Optional[list[MemberFeaturesConfigurationResult]] = Field(default=UNSET, alias="Features")
    """Contains information about the status of the features for the member account."""


class MemberDataSourceConfigurationDict(TypedDict):
    account_id: str
    data_sources: DataSourceConfigurationsResultDict
    features: NotRequired[list[MemberFeaturesConfigurationResultDict]]
