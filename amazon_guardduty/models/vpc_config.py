from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .security_group import SecurityGroup, SecurityGroupDict


class VpcConfig(SdkBaseModel):
    subnet_ids: Optional[list[str]] = Field(default=UNSET, alias="SubnetIds")
    """The identifiers of the subnets that are associated with your Lambda function."""

    vpc_id: Optional[str] = Field(default=UNSET, alias="VpcId")
    """The identifier of the Amazon Virtual Private Cloud."""

    security_groups: Optional[list[SecurityGroup]] = Field(default=UNSET, alias="SecurityGroups")
    """The identifier of the security group attached to the Lambda function."""


class VpcConfigDict(TypedDict):
    subnet_ids: NotRequired[list[str]]
    vpc_id: NotRequired[str]
    security_groups: NotRequired[list[SecurityGroupDict]]
