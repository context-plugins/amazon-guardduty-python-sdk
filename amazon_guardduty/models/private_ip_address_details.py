from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class PrivateIpAddressDetails(SdkBaseModel):
    private_dns_name: Optional[str] = Field(default=UNSET, alias="PrivateDnsName")
    """The private DNS name of the EC2 instance."""

    private_ip_address: Optional[str] = Field(default=UNSET, alias="PrivateIpAddress")
    """The private IP address of the EC2 instance."""


class PrivateIpAddressDetailsDict(TypedDict):
    private_dns_name: NotRequired[str]
    private_ip_address: NotRequired[str]
