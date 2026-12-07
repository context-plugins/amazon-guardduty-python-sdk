from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .data_source_configurations_result import DataSourceConfigurationsResult, DataSourceConfigurationsResultDict
from .detector_feature_configuration_result import (
    DetectorFeatureConfigurationResult,
    DetectorFeatureConfigurationResultDict,
)
from .enums.finding_publishing_frequency import FindingPublishingFrequencyOrStr
from .enums.status_get_detector_response import StatusGetDetectorResponseOrStr


class GetDetectorResponse(SdkBaseModel):
    created_at: Optional[str] = Field(default=UNSET, alias="CreatedAt")
    """The timestamp of when the detector was created."""

    finding_publishing_frequency: Optional[FindingPublishingFrequencyOrStr] = Field(
        default=UNSET, alias="FindingPublishingFrequency"
    )
    """The publishing frequency of the finding."""

    service_role: str = Field(alias="ServiceRole")
    """The GuardDuty service role."""

    status: StatusGetDetectorResponseOrStr = Field(alias="Status")
    """The detector status."""

    updated_at: Optional[str] = Field(default=UNSET, alias="UpdatedAt")
    """The last-updated timestamp for the detector."""

    data_sources: Optional[DataSourceConfigurationsResult] = Field(default=UNSET, alias="DataSources")
    tags: Optional[dict[str, str]] = Field(default=UNSET, alias="Tags")
    """The tags of the detector resource."""

    features: Optional[list[DetectorFeatureConfigurationResult]] = Field(default=UNSET, alias="Features")
    """Describes the features that have been enabled for the detector."""


class GetDetectorResponseDict(TypedDict):
    created_at: NotRequired[str]
    finding_publishing_frequency: NotRequired[FindingPublishingFrequencyOrStr]
    service_role: str
    status: StatusGetDetectorResponseOrStr
    updated_at: NotRequired[str]
    data_sources: NotRequired[DataSourceConfigurationsResultDict]
    tags: NotRequired[dict[str, str]]
    features: NotRequired[list[DetectorFeatureConfigurationResultDict]]
