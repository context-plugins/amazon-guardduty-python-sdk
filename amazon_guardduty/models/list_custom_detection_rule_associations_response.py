from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .association_summary import AssociationSummary, AssociationSummaryDict


class ListCustomDetectionRuleAssociationsResponse(SdkBaseModel):
    rule_associations: list[AssociationSummary] = Field(alias="RuleAssociations")
    """A list of custom detection rule association summaries."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """A pagination token to retrieve the next page of results. If this field is empty, there are no additional
    results."""


class ListCustomDetectionRuleAssociationsResponseDict(TypedDict):
    rule_associations: list[AssociationSummaryDict]
    next_token: NotRequired[str]
