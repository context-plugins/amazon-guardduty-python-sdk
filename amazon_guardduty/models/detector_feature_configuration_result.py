from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .detector_additional_configuration_result import (
    DetectorAdditionalConfigurationResult,
    DetectorAdditionalConfigurationResultDict,
)
from .enums.managed_by_variant_wescra import ManagedByVariantWescraOrStr
from .enums.name_detector_feature_configuration_result import NameDetectorFeatureConfigurationResultOrStr
from .enums.status_variant_tlulrd import StatusVariantTlulrdOrStr


class DetectorFeatureConfigurationResult(SdkBaseModel):
    name: Optional[NameDetectorFeatureConfigurationResultOrStr] = Field(default=UNSET, alias="Name")
    """Indicates the name of the feature that can be enabled for the detector."""

    status: Optional[StatusVariantTlulrdOrStr] = Field(default=UNSET, alias="Status")
    """Indicates the status of the feature that is enabled for the detector."""

    updated_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="UpdatedAt")
    """The timestamp at which the feature object was updated."""

    additional_configuration: Optional[list[DetectorAdditionalConfigurationResult]] = Field(
        default=UNSET, alias="AdditionalConfiguration"
    )
    """Additional configuration for a resource."""

    managed_by: Optional[ManagedByVariantWescraOrStr] = Field(default=UNSET, alias="ManagedBy")
    """Indicates what manages the feature. A value of GUARDDUTY_POLICY means a GuardDuty policy manages the feature."""


class DetectorFeatureConfigurationResultDict(TypedDict):
    name: NotRequired[NameDetectorFeatureConfigurationResultOrStr]
    status: NotRequired[StatusVariantTlulrdOrStr]
    updated_at: NotRequired[RFC3339DateTime]
    additional_configuration: NotRequired[list[DetectorAdditionalConfigurationResultDict]]
    managed_by: NotRequired[ManagedByVariantWescraOrStr]
