from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DetectorMemberDetectorGetRequest(SdkBaseModel):
    account_ids: list[str] = Field(alias="AccountIds")
    """A list of member account IDs."""


class DetectorMemberDetectorGetRequestDict(TypedDict):
    account_ids: list[str]
