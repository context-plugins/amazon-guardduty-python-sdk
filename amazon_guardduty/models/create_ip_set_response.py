from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class CreateIpSetResponse(SdkBaseModel):
    ip_set_id: str = Field(alias="IpSetId")
    """The ID of the IPSet resource."""


class CreateIpSetResponseDict(TypedDict):
    ip_set_id: str
