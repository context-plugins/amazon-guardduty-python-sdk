from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DetectorFindingsCreateRequest(SdkBaseModel):
    finding_types: Optional[list[str]] = Field(default=UNSET, alias="FindingTypes")
    """The types of sample findings to generate."""


class DetectorFindingsCreateRequestDict(TypedDict):
    finding_types: NotRequired[list[str]]
