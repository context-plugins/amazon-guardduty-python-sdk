from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.criterion_key_filter_criterion import CriterionKeyFilterCriterionOrStr
from .filter_condition import FilterCondition, FilterConditionDict


class FilterCriterion(SdkBaseModel):
    criterion_key: Optional[CriterionKeyFilterCriterionOrStr] = Field(default=UNSET, alias="CriterionKey")
    """An enum value representing possible scan properties to match with given scan entries."""

    filter_condition: Optional[FilterCondition] = Field(default=UNSET, alias="FilterCondition")


class FilterCriterionDict(TypedDict):
    criterion_key: NotRequired[CriterionKeyFilterCriterionOrStr]
    filter_condition: NotRequired[FilterConditionDict]
