from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.order_by_sort_criteria import OrderBySortCriteriaOrStr


class SortCriteria(SdkBaseModel):
    attribute_name: Optional[str] = Field(default=UNSET, alias="AttributeName")
    """Represents the finding attribute, such as accountId, that sorts the findings."""

    order_by: Optional[OrderBySortCriteriaOrStr] = Field(default=UNSET, alias="OrderBy")
    """The order by which the sorted findings are to be displayed."""


class SortCriteriaDict(TypedDict):
    attribute_name: NotRequired[str]
    order_by: NotRequired[OrderBySortCriteriaOrStr]
