from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class CreateTrustedEntitySetResponse(SdkBaseModel):
    trusted_entity_set_id: str = Field(alias="TrustedEntitySetId")
    """The ID returned by GuardDuty after creation of the trusted entity set resource."""


class CreateTrustedEntitySetResponseDict(TypedDict):
    trusted_entity_set_id: str
