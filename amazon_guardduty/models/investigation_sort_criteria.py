from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.attribute_name_amazon_guard_duty_investigation_api import AttributeNameAmazonGuardDutyInvestigationApiOrStr
from .enums.order_by_amazon_guard_duty_investigation_api import OrderByAmazonGuardDutyInvestigationApiOrStr


class InvestigationSortCriteria(SdkBaseModel):
    attribute_name: Optional[AttributeNameAmazonGuardDutyInvestigationApiOrStr] = Field(
        default=UNSET, alias="AttributeName"
    )
    """The attribute by which to sort investigations."""

    order_by: Optional[OrderByAmazonGuardDutyInvestigationApiOrStr] = Field(default=UNSET, alias="OrderBy")
    """The order in which the sorted results are to be displayed."""


class InvestigationSortCriteriaDict(TypedDict):
    attribute_name: NotRequired[AttributeNameAmazonGuardDutyInvestigationApiOrStr]
    order_by: NotRequired[OrderByAmazonGuardDutyInvestigationApiOrStr]
