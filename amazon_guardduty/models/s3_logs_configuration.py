from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class S3LogsConfiguration(SdkBaseModel):
    enable: bool = Field(alias="Enable")
    """The status of S3 data event logs as a data source."""


class S3LogsConfigurationDict(TypedDict):
    enable: bool
