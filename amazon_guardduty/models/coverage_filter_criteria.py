from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .coverage_filter_criterion import CoverageFilterCriterion, CoverageFilterCriterionDict


class CoverageFilterCriteria(SdkBaseModel):
    filter_criterion: Optional[list[CoverageFilterCriterion]] = Field(default=UNSET, alias="FilterCriterion")
    """Represents a condition that when matched will be added to the response of the operation."""


class CoverageFilterCriteriaDict(TypedDict):
    filter_criterion: NotRequired[list[CoverageFilterCriterionDict]]
