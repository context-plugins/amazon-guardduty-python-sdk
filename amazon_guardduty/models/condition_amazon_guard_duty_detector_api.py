from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ConditionAmazonGuardDutyDetectorApi(SdkBaseModel):
    eq: Optional[list[str]] = Field(default=UNSET, alias="Eq")
    """Represents the equal condition to be applied to a single field when querying for findings. Max values: 50"""

    neq: Optional[list[str]] = Field(default=UNSET, alias="Neq")
    """Represents the not equal condition to be applied to a single field when querying for findings. Max values: 50"""

    gt: Optional[int] = Field(default=UNSET, alias="Gt")
    """Represents a greater than condition to be applied to a single field when querying for findings."""

    gte: Optional[int] = Field(default=UNSET, alias="Gte")
    """Represents a greater than or equal condition to be applied to a single field when querying for findings."""

    lt: Optional[int] = Field(default=UNSET, alias="Lt")
    """Represents a less than condition to be applied to a single field when querying for findings."""

    lte: Optional[int] = Field(default=UNSET, alias="Lte")
    """Represents a less than or equal condition to be applied to a single field when querying for findings."""

    equals: Optional[list[str]] = Field(default=UNSET, alias="Equals")
    """Represents an equal condition to be applied to a single field when querying for findings. Max values: 50"""

    not_equals: Optional[list[str]] = Field(default=UNSET, alias="NotEquals")
    """Represents a not equal condition to be applied to a single field when querying for findings. Max values: 50"""

    greater_than: Optional[int] = Field(default=UNSET, alias="GreaterThan")
    """Represents a greater than condition to be applied to a single field when querying for findings."""

    greater_than_or_equal: Optional[int] = Field(default=UNSET, alias="GreaterThanOrEqual")
    """Represents a greater than or equal condition to be applied to a single field when querying for findings."""

    less_than: Optional[int] = Field(default=UNSET, alias="LessThan")
    """Represents a less than condition to be applied to a single field when querying for findings."""

    less_than_or_equal: Optional[int] = Field(default=UNSET, alias="LessThanOrEqual")
    """Represents a less than or equal condition to be applied to a single field when querying for findings."""

    matches: Optional[list[str]] = Field(default=UNSET, alias="Matches")
    """Represents the match condition to be applied to a single field when querying for findings. The matches condition
    is available only for create-filter and update-filter APIs."""

    not_matches: Optional[list[str]] = Field(default=UNSET, alias="NotMatches")
    """Represents the not match condition to be applied to a single field when querying for findings. The not-matches
    condition is available only for create-filter and update-filter APIs."""


class ConditionAmazonGuardDutyDetectorApiDict(TypedDict):
    eq: NotRequired[list[str]]
    neq: NotRequired[list[str]]
    gt: NotRequired[int]
    gte: NotRequired[int]
    lt: NotRequired[int]
    lte: NotRequired[int]
    equals: NotRequired[list[str]]
    not_equals: NotRequired[list[str]]
    greater_than: NotRequired[int]
    greater_than_or_equal: NotRequired[int]
    less_than: NotRequired[int]
    less_than_or_equal: NotRequired[int]
    matches: NotRequired[list[str]]
    not_matches: NotRequired[list[str]]
