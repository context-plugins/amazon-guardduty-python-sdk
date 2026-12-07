from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .private_ip_address_details import PrivateIpAddressDetails, PrivateIpAddressDetailsDict
from .security_group import SecurityGroup, SecurityGroupDict


class NetworkInterface(SdkBaseModel):
    ipv6_addresses: Optional[list[str]] = Field(default=UNSET, alias="Ipv6Addresses")
    """A list of IPv6 addresses for the EC2 instance."""

    network_interface_id: Optional[str] = Field(default=UNSET, alias="NetworkInterfaceId")
    """The ID of the network interface."""

    private_dns_name: Optional[str] = Field(default=UNSET, alias="PrivateDnsName")
    """The private DNS name of the EC2 instance."""

    private_ip_address: Optional[str] = Field(default=UNSET, alias="PrivateIpAddress")
    """The private IP address of the EC2 instance."""

    private_ip_addresses: Optional[list[PrivateIpAddressDetails]] = Field(default=UNSET, alias="PrivateIpAddresses")
    """Other private IP address information of the EC2 instance."""

    public_dns_name: Optional[str] = Field(default=UNSET, alias="PublicDnsName")
    """The public DNS name of the EC2 instance."""

    public_ip: Optional[str] = Field(default=UNSET, alias="PublicIp")
    """The public IP address of the EC2 instance."""

    security_groups: Optional[list[SecurityGroup]] = Field(default=UNSET, alias="SecurityGroups")
    """The security groups associated with the EC2 instance."""

    subnet_id: Optional[str] = Field(default=UNSET, alias="SubnetId")
    """The subnet ID of the EC2 instance."""

    vpc_id: Optional[str] = Field(default=UNSET, alias="VpcId")
    """The VPC ID of the EC2 instance."""


class NetworkInterfaceDict(TypedDict):
    ipv6_addresses: NotRequired[list[str]]
    network_interface_id: NotRequired[str]
    private_dns_name: NotRequired[str]
    private_ip_address: NotRequired[str]
    private_ip_addresses: NotRequired[list[PrivateIpAddressDetailsDict]]
    public_dns_name: NotRequired[str]
    public_ip: NotRequired[str]
    security_groups: NotRequired[list[SecurityGroupDict]]
    subnet_id: NotRequired[str]
    vpc_id: NotRequired[str]
