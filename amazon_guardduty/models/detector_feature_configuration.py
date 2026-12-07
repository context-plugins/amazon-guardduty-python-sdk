from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .detector_additional_configuration import DetectorAdditionalConfiguration, DetectorAdditionalConfigurationDict
from .enums.name_detector_feature_configuration import NameDetectorFeatureConfigurationOrStr
from .enums.status_variant_ovrfnh import StatusVariantOvrfnhOrStr


class DetectorFeatureConfiguration(SdkBaseModel):
    name: Optional[NameDetectorFeatureConfigurationOrStr] = Field(default=UNSET, alias="Name")
    """The name of the feature."""

    status: Optional[StatusVariantOvrfnhOrStr] = Field(default=UNSET, alias="Status")
    """The status of the feature."""

    additional_configuration: Optional[list[DetectorAdditionalConfiguration]] = Field(
        default=UNSET, alias="AdditionalConfiguration"
    )
    """Additional configuration for a resource."""


class DetectorFeatureConfigurationDict(TypedDict):
    name: NotRequired[NameDetectorFeatureConfigurationOrStr]
    status: NotRequired[StatusVariantOvrfnhOrStr]
    additional_configuration: NotRequired[list[DetectorAdditionalConfigurationDict]]
