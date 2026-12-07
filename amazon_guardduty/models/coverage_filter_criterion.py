from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .coverage_filter_condition import CoverageFilterCondition, CoverageFilterConditionDict
from .enums.criterion_key import CriterionKeyOrStr


class CoverageFilterCriterion(SdkBaseModel):
    criterion_key: Optional[CriterionKeyOrStr] = Field(default=UNSET, alias="CriterionKey")
    """An enum value representing possible filter fields. Replace the enum value CLUSTER_NAME with EKS_CLUSTER_NAME.
    CLUSTER_NAME has been deprecated."""

    filter_condition: Optional[CoverageFilterCondition] = Field(default=UNSET, alias="FilterCondition")


class CoverageFilterCriterionDict(TypedDict):
    criterion_key: NotRequired[CriterionKeyOrStr]
    filter_condition: NotRequired[CoverageFilterConditionDict]
