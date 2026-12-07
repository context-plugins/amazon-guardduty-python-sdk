from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .data_source_configurations import DataSourceConfigurations, DataSourceConfigurationsDict
from .member_features_configuration import MemberFeaturesConfiguration, MemberFeaturesConfigurationDict


class DetectorMemberDetectorUpdateRequest(SdkBaseModel):
    account_ids: list[str] = Field(alias="AccountIds")
    """A list of member account IDs to be updated."""

    data_sources: Optional[DataSourceConfigurations] = Field(default=UNSET, alias="DataSources")
    features: Optional[list[MemberFeaturesConfiguration]] = Field(default=UNSET, alias="Features")
    """A list of features that will be updated for the specified member accounts."""


class DetectorMemberDetectorUpdateRequestDict(TypedDict):
    account_ids: list[str]
    data_sources: NotRequired[DataSourceConfigurationsDict]
    features: NotRequired[list[MemberFeaturesConfigurationDict]]
