from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .association_detail import AssociationDetail, AssociationDetailDict


class CreateCustomDetectionRuleAssociationResponse(SdkBaseModel):
    rule_association: AssociationDetail = Field(alias="RuleAssociation")


class CreateCustomDetectionRuleAssociationResponseDict(TypedDict):
    rule_association: AssociationDetailDict
