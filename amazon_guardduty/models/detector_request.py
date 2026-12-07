from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .data_source_configurations import DataSourceConfigurations, DataSourceConfigurationsDict
from .detector_feature_configuration import DetectorFeatureConfiguration, DetectorFeatureConfigurationDict
from .enums.finding_publishing_frequency_detector_request import FindingPublishingFrequencyDetectorRequestOrStr


class DetectorRequest(SdkBaseModel):
    enable: bool = Field(alias="Enable")
    """A Boolean value that specifies whether the detector is to be enabled."""

    client_token: Optional[str] = Field(default=UNSET, alias="ClientToken")
    """The idempotency token for the create request."""

    finding_publishing_frequency: Optional[FindingPublishingFrequencyDetectorRequestOrStr] = Field(
        default=UNSET, alias="FindingPublishingFrequency"
    )
    """A value that specifies how frequently updated findings are exported."""

    data_sources: Optional[DataSourceConfigurations] = Field(default=UNSET, alias="DataSources")
    tags: Optional[dict[str, str]] = Field(default=UNSET, alias="Tags")
    """The tags to be added to a new detector resource."""

    features: Optional[list[DetectorFeatureConfiguration]] = Field(default=UNSET, alias="Features")
    """A list of features that will be configured for the detector."""


class DetectorRequestDict(TypedDict):
    enable: bool
    client_token: NotRequired[str]
    finding_publishing_frequency: NotRequired[FindingPublishingFrequencyDetectorRequestOrStr]
    data_sources: NotRequired[DataSourceConfigurationsDict]
    tags: NotRequired[dict[str, str]]
    features: NotRequired[list[DetectorFeatureConfigurationDict]]
