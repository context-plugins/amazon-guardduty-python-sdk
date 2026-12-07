from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Ec2Vpc(SdkBaseModel):
    ec2_instance_uids: Optional[list[str]] = Field(default=UNSET, alias="Ec2InstanceUids")
    """A list of unique identifiers for the compromised Amazon EC2 instances that were launched within the same Virtual
    Private Cloud (VPC)."""


class Ec2VpcDict(TypedDict):
    ec2_instance_uids: NotRequired[list[str]]
