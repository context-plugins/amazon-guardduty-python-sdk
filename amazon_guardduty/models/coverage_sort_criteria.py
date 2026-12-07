from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.attribute_name import AttributeNameOrStr
from .enums.order_by import OrderByOrStr


class CoverageSortCriteria(SdkBaseModel):
    attribute_name: Optional[AttributeNameOrStr] = Field(default=UNSET, alias="AttributeName")
    """Represents the field name used to sort the coverage details. Replace the enum value CLUSTER_NAME with
    EKS_CLUSTER_NAME. CLUSTER_NAME has been deprecated."""

    order_by: Optional[OrderByOrStr] = Field(default=UNSET, alias="OrderBy")
    """The order in which the sorted findings are to be displayed."""


class CoverageSortCriteriaDict(TypedDict):
    attribute_name: NotRequired[AttributeNameOrStr]
    order_by: NotRequired[OrderByOrStr]
