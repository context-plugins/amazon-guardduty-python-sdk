from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .condition_amazon_guard_duty_detector_api import (
    ConditionAmazonGuardDutyDetectorApi,
    ConditionAmazonGuardDutyDetectorApiDict,
)


class FindingCriteria(SdkBaseModel):
    criterion: Optional[dict[str, ConditionAmazonGuardDutyDetectorApi]] = Field(default=UNSET, alias="Criterion")
    """Represents a map of finding properties that match specified conditions and values when querying findings."""


class FindingCriteriaDict(TypedDict):
    criterion: NotRequired[dict[str, ConditionAmazonGuardDutyDetectorApiDict]]
