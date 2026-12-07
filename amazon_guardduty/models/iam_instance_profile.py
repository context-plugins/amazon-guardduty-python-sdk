from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class IamInstanceProfile(SdkBaseModel):
    arn: Optional[str] = Field(default=UNSET, alias="Arn")
    """The profile ARN of the EC2 instance."""

    id: Optional[str] = Field(default=UNSET, alias="Id")
    """The profile ID of the EC2 instance."""


class IamInstanceProfileDict(TypedDict):
    arn: NotRequired[str]
    id: NotRequired[str]
