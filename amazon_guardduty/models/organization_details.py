from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .organization_statistics import OrganizationStatistics, OrganizationStatisticsDict


class OrganizationDetails(SdkBaseModel):
    updated_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="UpdatedAt")
    """The timestamp at which the organization statistics was last updated. This is in UTC format."""

    organization_statistics: Optional[OrganizationStatistics] = Field(default=UNSET, alias="OrganizationStatistics")


class OrganizationDetailsDict(TypedDict):
    updated_at: NotRequired[RFC3339DateTime]
    organization_statistics: NotRequired[OrganizationStatisticsDict]
