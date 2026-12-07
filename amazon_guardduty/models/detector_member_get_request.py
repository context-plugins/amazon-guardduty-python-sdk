from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DetectorMemberGetRequest(SdkBaseModel):
    account_ids: list[str] = Field(alias="AccountIds")
    """A list of account IDs of the GuardDuty member accounts that you want to describe."""


class DetectorMemberGetRequestDict(TypedDict):
    account_ids: list[str]
