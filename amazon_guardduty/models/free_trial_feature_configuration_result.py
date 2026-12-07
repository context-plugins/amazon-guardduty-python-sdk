from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.name_amazon_guard_duty_detector_api import NameAmazonGuardDutyDetectorApiOrStr


class FreeTrialFeatureConfigurationResult(SdkBaseModel):
    name: Optional[NameAmazonGuardDutyDetectorApiOrStr] = Field(default=UNSET, alias="Name")
    """The name of the feature for which the free trial is configured."""

    free_trial_days_remaining: Optional[int] = Field(default=UNSET, alias="FreeTrialDaysRemaining")
    """The number of the remaining free trial days for the feature."""


class FreeTrialFeatureConfigurationResultDict(TypedDict):
    name: NotRequired[NameAmazonGuardDutyDetectorApiOrStr]
    free_trial_days_remaining: NotRequired[int]
