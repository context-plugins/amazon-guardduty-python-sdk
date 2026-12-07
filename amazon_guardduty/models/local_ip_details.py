from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class LocalIpDetails(SdkBaseModel):
    ip_address_v4: Optional[str] = Field(default=UNSET, alias="IpAddressV4")
    """The IPv4 local address of the connection."""

    ip_address_v6: Optional[str] = Field(default=UNSET, alias="IpAddressV6")
    """The IPv6 local address of the connection."""


class LocalIpDetailsDict(TypedDict):
    ip_address_v4: NotRequired[str]
    ip_address_v6: NotRequired[str]
