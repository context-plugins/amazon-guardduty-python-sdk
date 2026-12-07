from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class CloudDetails(SdkBaseModel):
    provider: Literal["AWS"] = Field(default="AWS", alias="Provider")
    """The cloud provider. Currently, only AWS is supported."""

    region: str = Field(alias="Region")
    """The Amazon Web Services Region in which the investigated resource resides."""

    account: str = Field(alias="Account")
    """The Amazon Web Services account ID of the investigated resource."""


class CloudDetailsDict(TypedDict):
    provider: Literal["AWS"]
    region: str
    account: str
