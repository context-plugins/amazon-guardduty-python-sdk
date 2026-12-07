from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DetectorMemberStopRequest(SdkBaseModel):
    account_ids: list[str] = Field(alias="AccountIds")
    """A list of account IDs for the member accounts to stop monitoring."""


class DetectorMemberStopRequestDict(TypedDict):
    account_ids: list[str]
