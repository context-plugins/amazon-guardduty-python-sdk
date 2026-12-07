from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DetectorFreeTrialDaysRemainingRequest(SdkBaseModel):
    account_ids: list[str] = Field(alias="AccountIds")
    """A list of account identifiers of the GuardDuty member account."""


class DetectorFreeTrialDaysRemainingRequestDict(TypedDict):
    account_ids: list[str]
