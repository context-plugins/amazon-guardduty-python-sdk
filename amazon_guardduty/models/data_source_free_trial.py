from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DataSourceFreeTrial(SdkBaseModel):
    free_trial_days_remaining: Optional[int] = Field(default=UNSET, alias="FreeTrialDaysRemaining")
    """A value that specifies the number of days left to use each enabled data source."""


class DataSourceFreeTrialDict(TypedDict):
    free_trial_days_remaining: NotRequired[int]
