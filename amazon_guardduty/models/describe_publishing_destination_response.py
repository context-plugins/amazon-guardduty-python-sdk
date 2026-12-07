from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .destination_properties import DestinationProperties, DestinationPropertiesDict
from .enums.status_pendingverification import StatusPendingverificationOrStr


class DescribePublishingDestinationResponse(SdkBaseModel):
    destination_id: str = Field(alias="DestinationId")
    """The ID of the publishing destination."""

    destination_type: Literal["S3"] = Field(default="S3", alias="DestinationType")
    """The type of publishing destination. Currently, only Amazon S3 buckets are supported."""

    status: StatusPendingverificationOrStr = Field(alias="Status")
    """The status of the publishing destination."""

    publishing_failure_start_timestamp: int = Field(alias="PublishingFailureStartTimestamp")
    """The time, in epoch millisecond format, at which GuardDuty was first unable to publish findings to the
    destination."""

    destination_properties: DestinationProperties = Field(alias="DestinationProperties")
    tags: Optional[dict[str, str]] = Field(default=UNSET, alias="Tags")
    """The tags of the publishing destination resource."""


class DescribePublishingDestinationResponseDict(TypedDict):
    destination_id: str
    destination_type: Literal["S3"]
    status: StatusPendingverificationOrStr
    publishing_failure_start_timestamp: int
    destination_properties: DestinationPropertiesDict
    tags: NotRequired[dict[str, str]]
