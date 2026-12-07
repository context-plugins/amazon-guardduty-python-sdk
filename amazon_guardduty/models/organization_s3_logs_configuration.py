from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class OrganizationS3LogsConfiguration(SdkBaseModel):
    auto_enable: bool = Field(alias="AutoEnable")
    """A value that contains information on whether S3 data event logs will be enabled automatically as a data source
    for the organization."""


class OrganizationS3LogsConfigurationDict(TypedDict):
    auto_enable: bool
