from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class SecurityGroup(SdkBaseModel):
    group_id: Optional[str] = Field(default=UNSET, alias="GroupId")
    """The security group ID of the EC2 instance."""

    group_name: Optional[str] = Field(default=UNSET, alias="GroupName")
    """The security group name of the EC2 instance."""


class SecurityGroupDict(TypedDict):
    group_id: NotRequired[str]
    group_name: NotRequired[str]
