from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .scan_condition import ScanCondition, ScanConditionDict


class ScanResourceCriteria(SdkBaseModel):
    include: Optional[dict[str, ScanCondition]] = Field(default=UNSET, alias="Include")
    """Represents condition that when matched will allow a malware scan for a certain resource."""

    exclude: Optional[dict[str, ScanCondition]] = Field(default=UNSET, alias="Exclude")
    """Represents condition that when matched will prevent a malware scan for a certain resource."""


class ScanResourceCriteriaDict(TypedDict):
    include: NotRequired[dict[str, ScanConditionDict]]
    exclude: NotRequired[dict[str, ScanConditionDict]]
