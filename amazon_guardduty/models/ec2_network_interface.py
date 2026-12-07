from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .private_ip_address_details import PrivateIpAddressDetails, PrivateIpAddressDetailsDict
from .security_group import SecurityGroup, SecurityGroupDict


class Ec2NetworkInterface(SdkBaseModel):
    ipv6_addresses: Optional[list[str]] = Field(default=UNSET, alias="Ipv6Addresses")
    """A list of IPv6 addresses for the Amazon EC2 instance."""

    private_ip_addresses: Optional[list[PrivateIpAddressDetails]] = Field(default=UNSET, alias="PrivateIpAddresses")
    """Other private IP address information of the Amazon EC2 instance."""

    public_ip: Optional[str] = Field(default=UNSET, alias="PublicIp")
    """The public IP address of the Amazon EC2 instance."""

    security_groups: Optional[list[SecurityGroup]] = Field(default=UNSET, alias="SecurityGroups")
    """The security groups associated with the Amazon EC2 instance."""

    sub_net_id: Optional[str] = Field(default=UNSET, alias="SubNetId")
    """The subnet ID of the Amazon EC2 instance."""

    vpc_id: Optional[str] = Field(default=UNSET, alias="VpcId")
    """The VPC ID of the Amazon EC2 instance."""


class Ec2NetworkInterfaceDict(TypedDict):
    ipv6_addresses: NotRequired[list[str]]
    private_ip_addresses: NotRequired[list[PrivateIpAddressDetailsDict]]
    public_ip: NotRequired[str]
    security_groups: NotRequired[list[SecurityGroupDict]]
    sub_net_id: NotRequired[str]
    vpc_id: NotRequired[str]
