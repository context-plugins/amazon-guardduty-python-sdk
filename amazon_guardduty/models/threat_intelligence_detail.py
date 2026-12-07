from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ThreatIntelligenceDetail(SdkBaseModel):
    threat_list_name: Optional[str] = Field(default=UNSET, alias="ThreatListName")
    """The name of the threat intelligence list that triggered the finding."""

    threat_names: Optional[list[str]] = Field(default=UNSET, alias="ThreatNames")
    """A list of names of the threats in the threat intelligence list that triggered the finding."""

    threat_file_sha256: Optional[str] = Field(default=UNSET, alias="ThreatFileSha256")
    """SHA256 of the file that generated the finding."""


class ThreatIntelligenceDetailDict(TypedDict):
    threat_list_name: NotRequired[str]
    threat_names: NotRequired[list[str]]
    threat_file_sha256: NotRequired[str]
