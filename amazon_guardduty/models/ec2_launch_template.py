from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Ec2LaunchTemplate(SdkBaseModel):
    ec2_instance_uids: Optional[list[str]] = Field(default=UNSET, alias="Ec2InstanceUids")
    """A list of unique identifiers for the compromised Amazon EC2 instances that share the same Amazon EC2 launch
    template."""

    version: Optional[str] = Field(default=UNSET, alias="Version")
    """Version of the EC2 launch template."""


class Ec2LaunchTemplateDict(TypedDict):
    ec2_instance_uids: NotRequired[list[str]]
    version: NotRequired[str]
