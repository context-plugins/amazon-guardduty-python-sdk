from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .port_probe_detail import PortProbeDetail, PortProbeDetailDict


class PortProbeAction(SdkBaseModel):
    blocked: Optional[bool] = Field(default=UNSET, alias="Blocked")
    """Indicates whether EC2 blocked the port probe to the instance, such as with an ACL."""

    port_probe_details: Optional[list[PortProbeDetail]] = Field(default=UNSET, alias="PortProbeDetails")
    """A list of objects related to port probe details."""


class PortProbeActionDict(TypedDict):
    blocked: NotRequired[bool]
    port_probe_details: NotRequired[list[PortProbeDetailDict]]
