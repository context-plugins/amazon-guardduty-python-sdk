from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Ec2Image(SdkBaseModel):
    ec2_instance_uids: Optional[list[str]] = Field(default=UNSET, alias="Ec2InstanceUids")
    """A list of unique identifiers for the compromised Amazon EC2 instances that were launched with the same Amazon
    Machine Image (AMI)."""


class Ec2ImageDict(TypedDict):
    ec2_instance_uids: NotRequired[list[str]]
