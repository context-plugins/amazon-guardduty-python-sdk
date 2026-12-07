from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .iam_instance_profile import IamInstanceProfile, IamInstanceProfileDict
from .product_code import ProductCode, ProductCodeDict


class Ec2Instance(SdkBaseModel):
    availability_zone: Optional[str] = Field(default=UNSET, alias="AvailabilityZone")
    """The availability zone of the Amazon EC2 instance. For more information, see Availability zones in the Amazon EC2
    User Guide."""

    image_description: Optional[str] = Field(default=UNSET, alias="ImageDescription")
    """The image description of the Amazon EC2 instance."""

    instance_state: Optional[str] = Field(default=UNSET, alias="InstanceState")
    """The state of the Amazon EC2 instance. For more information, see Amazon EC2 instance state changes in the Amazon
    EC2 User Guide."""

    iam_instance_profile: Optional[IamInstanceProfile] = Field(default=UNSET, alias="IamInstanceProfile")
    instance_type: Optional[str] = Field(default=UNSET, alias="InstanceType")
    """Type of the Amazon EC2 instance."""

    outpost_arn: Optional[str] = Field(default=UNSET, alias="OutpostArn")
    """The Amazon Resource Name (ARN) of the Amazon Web Services Outpost. This shows applicable Amazon Web Services
    Outposts instances."""

    platform: Optional[str] = Field(default=UNSET, alias="Platform")
    """The platform of the Amazon EC2 instance."""

    product_codes: Optional[list[ProductCode]] = Field(default=UNSET, alias="ProductCodes")
    """The product code of the Amazon EC2 instance."""

    ec2_network_interface_uids: Optional[list[str]] = Field(default=UNSET, alias="Ec2NetworkInterfaceUids")
    """The ID of the network interface."""


class Ec2InstanceDict(TypedDict):
    availability_zone: NotRequired[str]
    image_description: NotRequired[str]
    instance_state: NotRequired[str]
    iam_instance_profile: NotRequired[IamInstanceProfileDict]
    instance_type: NotRequired[str]
    outpost_arn: NotRequired[str]
    platform: NotRequired[str]
    product_codes: NotRequired[list[ProductCodeDict]]
    ec2_network_interface_uids: NotRequired[list[str]]
