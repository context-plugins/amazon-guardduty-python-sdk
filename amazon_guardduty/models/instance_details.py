from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .iam_instance_profile import IamInstanceProfile, IamInstanceProfileDict
from .network_interface import NetworkInterface, NetworkInterfaceDict
from .product_code import ProductCode, ProductCodeDict
from .tag_model import TagModel, TagModelDict


class InstanceDetails(SdkBaseModel):
    availability_zone: Optional[str] = Field(default=UNSET, alias="AvailabilityZone")
    """The Availability Zone of the EC2 instance."""

    iam_instance_profile: Optional[IamInstanceProfile] = Field(default=UNSET, alias="IamInstanceProfile")
    image_description: Optional[str] = Field(default=UNSET, alias="ImageDescription")
    """The image description of the EC2 instance."""

    image_id: Optional[str] = Field(default=UNSET, alias="ImageId")
    """The image ID of the EC2 instance."""

    instance_id: Optional[str] = Field(default=UNSET, alias="InstanceId")
    """The ID of the EC2 instance."""

    instance_state: Optional[str] = Field(default=UNSET, alias="InstanceState")
    """The state of the EC2 instance."""

    instance_type: Optional[str] = Field(default=UNSET, alias="InstanceType")
    """The type of the EC2 instance."""

    outpost_arn: Optional[str] = Field(default=UNSET, alias="OutpostArn")
    """The Amazon Resource Name (ARN) of the Amazon Web Services Outpost. Only applicable to Amazon Web Services
    Outposts instances."""

    launch_time: Optional[str] = Field(default=UNSET, alias="LaunchTime")
    """The launch time of the EC2 instance."""

    network_interfaces: Optional[list[NetworkInterface]] = Field(default=UNSET, alias="NetworkInterfaces")
    """The elastic network interface information of the EC2 instance."""

    platform: Optional[str] = Field(default=UNSET, alias="Platform")
    """The platform of the EC2 instance."""

    product_codes: Optional[list[ProductCode]] = Field(default=UNSET, alias="ProductCodes")
    """The product code of the EC2 instance."""

    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """The tags of the EC2 instance."""


class InstanceDetailsDict(TypedDict):
    availability_zone: NotRequired[str]
    iam_instance_profile: NotRequired[IamInstanceProfileDict]
    image_description: NotRequired[str]
    image_id: NotRequired[str]
    instance_id: NotRequired[str]
    instance_state: NotRequired[str]
    instance_type: NotRequired[str]
    outpost_arn: NotRequired[str]
    launch_time: NotRequired[str]
    network_interfaces: NotRequired[list[NetworkInterfaceDict]]
    platform: NotRequired[str]
    product_codes: NotRequired[list[ProductCodeDict]]
    tags: NotRequired[list[TagModelDict]]
