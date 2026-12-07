from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.status_s3_logs_configuration_result import StatusS3LogsConfigurationResultOrStr


class S3LogsConfigurationResult(SdkBaseModel):
    status: StatusS3LogsConfigurationResultOrStr = Field(alias="Status")
    """A value that describes whether S3 data event logs are automatically enabled for new members of the
    organization."""


class S3LogsConfigurationResultDict(TypedDict):
    status: StatusS3LogsConfigurationResultOrStr
