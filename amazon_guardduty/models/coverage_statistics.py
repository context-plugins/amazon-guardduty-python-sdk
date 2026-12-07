from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CoverageStatistics(SdkBaseModel):
    count_by_resource_type: Optional[dict[str, int]] = Field(default=UNSET, alias="CountByResourceType")
    """Represents coverage statistics for EKS clusters aggregated by resource type."""

    count_by_coverage_status: Optional[dict[str, int]] = Field(default=UNSET, alias="CountByCoverageStatus")
    """Represents coverage statistics for EKS clusters aggregated by coverage status."""


class CoverageStatisticsDict(TypedDict):
    count_by_resource_type: NotRequired[dict[str, int]]
    count_by_coverage_status: NotRequired[dict[str, int]]
