from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .destination_properties import DestinationProperties, DestinationPropertiesDict


class DetectorPublishingDestinationRequestUpdatePublishingDestination(SdkBaseModel):
    destination_properties: Optional[DestinationProperties] = Field(default=UNSET, alias="DestinationProperties")


class DetectorPublishingDestinationRequestUpdatePublishingDestinationDict(TypedDict):
    destination_properties: NotRequired[DestinationPropertiesDict]
