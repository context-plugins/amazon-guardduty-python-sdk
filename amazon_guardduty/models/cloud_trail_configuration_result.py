from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.status_amazon_guard_duty_detector_api import StatusAmazonGuardDutyDetectorApiOrStr


class CloudTrailConfigurationResult(SdkBaseModel):
    status: StatusAmazonGuardDutyDetectorApiOrStr = Field(alias="Status")
    """Describes whether CloudTrail is enabled as a data source for the detector."""


class CloudTrailConfigurationResultDict(TypedDict):
    status: StatusAmazonGuardDutyDetectorApiOrStr
