from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .data_source_configurations import DataSourceConfigurations, DataSourceConfigurationsDict
from .detector_feature_configuration import DetectorFeatureConfiguration, DetectorFeatureConfigurationDict
from .enums.finding_publishing_frequency_detector_request_update_detector import (
    FindingPublishingFrequencyDetectorRequestUpdateDetectorOrStr,
)


class DetectorRequestUpdateDetector(SdkBaseModel):
    enable: Optional[bool] = Field(default=UNSET, alias="Enable")
    """Specifies whether the detector is enabled or not enabled."""

    finding_publishing_frequency: Optional[FindingPublishingFrequencyDetectorRequestUpdateDetectorOrStr] = Field(
        default=UNSET, alias="FindingPublishingFrequency"
    )
    """An enum value that specifies how frequently findings are exported, such as to CloudWatch Events."""

    data_sources: Optional[DataSourceConfigurations] = Field(default=UNSET, alias="DataSources")
    features: Optional[list[DetectorFeatureConfiguration]] = Field(default=UNSET, alias="Features")
    """Provides the features that will be updated for the detector."""


class DetectorRequestUpdateDetectorDict(TypedDict):
    enable: NotRequired[bool]
    finding_publishing_frequency: NotRequired[FindingPublishingFrequencyDetectorRequestUpdateDetectorOrStr]
    data_sources: NotRequired[DataSourceConfigurationsDict]
    features: NotRequired[list[DetectorFeatureConfigurationDict]]
