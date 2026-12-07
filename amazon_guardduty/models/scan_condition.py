from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .scan_condition_pair import ScanConditionPair, ScanConditionPairDict


class ScanCondition(SdkBaseModel):
    map_equals: list[ScanConditionPair] = Field(alias="MapEquals")
    """Represents an mapEqual condition to be applied to a single field when triggering for malware scan."""


class ScanConditionDict(TypedDict):
    map_equals: list[ScanConditionPairDict]
