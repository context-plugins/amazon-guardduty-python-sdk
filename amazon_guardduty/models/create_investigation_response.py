from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class CreateInvestigationResponse(SdkBaseModel):
    investigation_id: str = Field(alias="InvestigationId")
    """The unique identifier of the newly created investigation."""


class CreateInvestigationResponseDict(TypedDict):
    investigation_id: str
