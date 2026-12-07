from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class CreateThreatEntitySetResponse(SdkBaseModel):
    threat_entity_set_id: str = Field(alias="ThreatEntitySetId")
    """The ID returned by GuardDuty after creation of the threat entity set resource."""


class CreateThreatEntitySetResponseDict(TypedDict):
    threat_entity_set_id: str
