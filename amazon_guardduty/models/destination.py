from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.status_pendingverification import StatusPendingverificationOrStr


class Destination(SdkBaseModel):
    destination_id: str = Field(alias="DestinationId")
    """The unique ID of the publishing destination."""

    destination_type: Literal["S3"] = Field(default="S3", alias="DestinationType")
    """The type of resource used for the publishing destination. Currently, only Amazon S3 buckets are supported."""

    status: StatusPendingverificationOrStr = Field(alias="Status")
    """The status of the publishing destination."""


class DestinationDict(TypedDict):
    destination_id: str
    destination_type: Literal["S3"]
    status: StatusPendingverificationOrStr
