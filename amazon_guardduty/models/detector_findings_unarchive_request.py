from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DetectorFindingsUnarchiveRequest(SdkBaseModel):
    finding_ids: list[str] = Field(alias="FindingIds")
    """The IDs of the findings to unarchive."""


class DetectorFindingsUnarchiveRequestDict(TypedDict):
    finding_ids: list[str]
