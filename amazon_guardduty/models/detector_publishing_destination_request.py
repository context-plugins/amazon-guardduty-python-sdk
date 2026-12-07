from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .destination_properties import DestinationProperties, DestinationPropertiesDict


class DetectorPublishingDestinationRequest(SdkBaseModel):
    destination_type: Literal["S3"] = Field(default="S3", alias="DestinationType")
    """The type of resource for the publishing destination. Currently only Amazon S3 buckets are supported."""

    destination_properties: DestinationProperties = Field(alias="DestinationProperties")
    client_token: Optional[str] = Field(default=UNSET, alias="ClientToken")
    """The idempotency token for the request."""

    tags: Optional[dict[str, str]] = Field(default=UNSET, alias="Tags")
    """The tags to be added to a new publishing destination resource."""


class DetectorPublishingDestinationRequestDict(TypedDict):
    destination_type: Literal["S3"]
    destination_properties: DestinationPropertiesDict
    client_token: NotRequired[str]
    tags: NotRequired[dict[str, str]]
