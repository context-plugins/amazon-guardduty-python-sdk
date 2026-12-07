from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .data_sources_free_trial import DataSourcesFreeTrial, DataSourcesFreeTrialDict
from .free_trial_feature_configuration_result import (
    FreeTrialFeatureConfigurationResult,
    FreeTrialFeatureConfigurationResultDict,
)


class AccountFreeTrialInfo(SdkBaseModel):
    account_id: Optional[str] = Field(default=UNSET, alias="AccountId")
    """The account identifier of the GuardDuty member account."""

    data_sources: Optional[DataSourcesFreeTrial] = Field(default=UNSET, alias="DataSources")
    features: Optional[list[FreeTrialFeatureConfigurationResult]] = Field(default=UNSET, alias="Features")
    """A list of features enabled for the GuardDuty account."""


class AccountFreeTrialInfoDict(TypedDict):
    account_id: NotRequired[str]
    data_sources: NotRequired[DataSourcesFreeTrialDict]
    features: NotRequired[list[FreeTrialFeatureConfigurationResultDict]]
