from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .investigation import Investigation, InvestigationDict


class GetInvestigationResponse(SdkBaseModel):
    investigation: Investigation = Field(alias="Investigation")


class GetInvestigationResponseDict(TypedDict):
    investigation: InvestigationDict
