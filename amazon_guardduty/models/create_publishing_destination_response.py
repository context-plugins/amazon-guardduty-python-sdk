from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class CreatePublishingDestinationResponse(SdkBaseModel):
    destination_id: str = Field(alias="DestinationId")
    """The ID of the publishing destination that is created."""


class CreatePublishingDestinationResponseDict(TypedDict):
    destination_id: str
