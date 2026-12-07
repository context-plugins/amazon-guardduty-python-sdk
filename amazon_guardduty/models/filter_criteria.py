from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .filter_criterion import FilterCriterion, FilterCriterionDict


class FilterCriteria(SdkBaseModel):
    filter_criterion: Optional[list[FilterCriterion]] = Field(default=UNSET, alias="FilterCriterion")
    """Represents a condition that when matched will be added to the response of the operation."""


class FilterCriteriaDict(TypedDict):
    filter_criterion: NotRequired[list[FilterCriterionDict]]
