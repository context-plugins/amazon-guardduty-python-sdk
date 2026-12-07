from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class OrganizationS3LogsConfigurationResult(SdkBaseModel):
    auto_enable: bool = Field(alias="AutoEnable")
    """A value that describes whether S3 data event logs are automatically enabled for new members of the
    organization."""


class OrganizationS3LogsConfigurationResultDict(TypedDict):
    auto_enable: bool
