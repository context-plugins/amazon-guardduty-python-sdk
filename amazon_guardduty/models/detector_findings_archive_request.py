from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DetectorFindingsArchiveRequest(SdkBaseModel):
    finding_ids: list[str] = Field(alias="FindingIds")
    """The IDs of the findings that you want to archive."""


class DetectorFindingsArchiveRequestDict(TypedDict):
    finding_ids: list[str]
