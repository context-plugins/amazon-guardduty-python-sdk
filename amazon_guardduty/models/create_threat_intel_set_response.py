from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class CreateThreatIntelSetResponse(SdkBaseModel):
    threat_intel_set_id: str = Field(alias="ThreatIntelSetId")
    """The ID of the ThreatIntelSet resource."""


class CreateThreatIntelSetResponseDict(TypedDict):
    threat_intel_set_id: str
