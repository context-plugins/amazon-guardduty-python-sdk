from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Ec2ImageDetails(SdkBaseModel):
    image_arn: Optional[str] = Field(default=UNSET, alias="ImageArn")
    """The Amazon Resource Name (ARN) of the EC2 AMI."""


class Ec2ImageDetailsDict(TypedDict):
    image_arn: NotRequired[str]
