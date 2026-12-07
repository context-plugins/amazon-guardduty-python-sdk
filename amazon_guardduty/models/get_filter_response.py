from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.action_get_filter_response import ActionGetFilterResponseOrStr
from .finding_criteria import FindingCriteria, FindingCriteriaDict


class GetFilterResponse(SdkBaseModel):
    name: str = Field(alias="Name")
    """The name of the filter."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """The description of the filter."""

    action: ActionGetFilterResponseOrStr = Field(alias="Action")
    """Specifies the action that is to be applied to the findings that match the filter."""

    rank: Optional[int] = Field(default=UNSET, alias="Rank")
    """Specifies the position of the filter in the list of current filters. Also specifies the order in which this
    filter is applied to the findings."""

    finding_criteria: FindingCriteria = Field(alias="FindingCriteria")
    tags: Optional[dict[str, str]] = Field(default=UNSET, alias="Tags")
    """The tags of the filter resource."""

    created_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreatedAt")
    """The timestamp when the filter was created. This field is not available for filters that were created before the
    lifecycle metadata feature was enabled (legacy filters)."""

    updated_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="UpdatedAt")
    """The timestamp when the filter was last updated. For legacy filters, this field is present only after the filter
    has been updated at least once since the lifecycle metadata feature was enabled."""

    version: Optional[int] = Field(default=UNSET, alias="Version")
    """The version of the filter. Every time the filter is updated, the version increments by 1. This field is not
    available for legacy filters that were created before the lifecycle metadata feature was enabled."""


class GetFilterResponseDict(TypedDict):
    name: str
    description: NotRequired[str]
    action: ActionGetFilterResponseOrStr
    rank: NotRequired[int]
    finding_criteria: FindingCriteriaDict
    tags: NotRequired[dict[str, str]]
    created_at: NotRequired[RFC3339DateTime]
    updated_at: NotRequired[RFC3339DateTime]
    version: NotRequired[int]
