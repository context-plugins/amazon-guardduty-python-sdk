from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class FilterCondition(SdkBaseModel):
    equals_value: Optional[str] = Field(default=UNSET, alias="EqualsValue")
    """Represents an equal condition to be applied to a single field when querying for scan entries."""

    greater_than: Optional[int] = Field(default=UNSET, alias="GreaterThan")
    """Represents a greater than condition to be applied to a single field when querying for scan entries."""

    less_than: Optional[int] = Field(default=UNSET, alias="LessThan")
    """Represents a less than condition to be applied to a single field when querying for scan entries."""


class FilterConditionDict(TypedDict):
    equals_value: NotRequired[str]
    greater_than: NotRequired[int]
    less_than: NotRequired[int]
