from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DetectorMemberStartRequest(SdkBaseModel):
    account_ids: list[str] = Field(alias="AccountIds")
    """A list of account IDs of the GuardDuty member accounts to start monitoring."""


class DetectorMemberStartRequestDict(TypedDict):
    account_ids: list[str]
