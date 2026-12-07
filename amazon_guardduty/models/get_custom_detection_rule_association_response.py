from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .association_detail import AssociationDetail, AssociationDetailDict


class GetCustomDetectionRuleAssociationResponse(SdkBaseModel):
    rule_association: AssociationDetail = Field(alias="RuleAssociation")
    tags: Optional[dict[str, str]] = Field(default=UNSET, alias="Tags")
    """The tags associated with the custom detection rule association resource."""


class GetCustomDetectionRuleAssociationResponseDict(TypedDict):
    rule_association: AssociationDetailDict
    tags: NotRequired[dict[str, str]]
