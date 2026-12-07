from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .coverage_resource_details import CoverageResourceDetails, CoverageResourceDetailsDict
from .enums.coverage_status import CoverageStatusOrStr


class CoverageResource(SdkBaseModel):
    resource_id: Optional[str] = Field(default=UNSET, alias="ResourceId")
    """The unique ID of the resource."""

    detector_id: Optional[str] = Field(default=UNSET, alias="DetectorId")
    """The unique ID of the GuardDuty detector associated with the resource."""

    account_id: Optional[str] = Field(default=UNSET, alias="AccountId")
    """The unique ID of the Amazon Web Services account."""

    resource_details: Optional[CoverageResourceDetails] = Field(default=UNSET, alias="ResourceDetails")
    coverage_status: Optional[CoverageStatusOrStr] = Field(default=UNSET, alias="CoverageStatus")
    """Represents the status of the EKS cluster coverage."""

    issue: Optional[str] = Field(default=UNSET, alias="Issue")
    """Represents the reason why a coverage status was UNHEALTHY for the EKS cluster."""

    updated_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="UpdatedAt")
    """The timestamp at which the coverage details for the resource were last updated. This is in UTC format."""


class CoverageResourceDict(TypedDict):
    resource_id: NotRequired[str]
    detector_id: NotRequired[str]
    account_id: NotRequired[str]
    resource_details: NotRequired[CoverageResourceDetailsDict]
    coverage_status: NotRequired[CoverageStatusOrStr]
    issue: NotRequired[str]
    updated_at: NotRequired[RFC3339DateTime]
