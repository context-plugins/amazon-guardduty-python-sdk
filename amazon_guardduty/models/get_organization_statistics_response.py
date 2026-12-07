from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .organization_details import OrganizationDetails, OrganizationDetailsDict


class GetOrganizationStatisticsResponse(SdkBaseModel):
    organization_details: Optional[OrganizationDetails] = Field(default=UNSET, alias="OrganizationDetails")


class GetOrganizationStatisticsResponseDict(TypedDict):
    organization_details: NotRequired[OrganizationDetailsDict]
