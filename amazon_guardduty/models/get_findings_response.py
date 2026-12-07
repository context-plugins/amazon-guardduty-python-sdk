from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .finding import Finding, FindingDict


class GetFindingsResponse(SdkBaseModel):
    findings: list[Finding] = Field(alias="Findings")
    """A list of findings."""


class GetFindingsResponseDict(TypedDict):
    findings: list[FindingDict]
