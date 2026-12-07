from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CoverageFilterCondition(SdkBaseModel):
    equals: Optional[list[str]] = Field(default=UNSET, alias="Equals")
    """Represents an equal condition that is applied to a single field while retrieving the coverage details."""

    not_equals: Optional[list[str]] = Field(default=UNSET, alias="NotEquals")
    """Represents a not equal condition that is applied to a single field while retrieving the coverage details."""


class CoverageFilterConditionDict(TypedDict):
    equals: NotRequired[list[str]]
    not_equals: NotRequired[list[str]]
