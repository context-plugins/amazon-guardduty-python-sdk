from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusS3LogsConfigurationResult(str, Enum):
    """A value that describes whether S3 data event logs are automatically enabled for new members of the
    organization."""

    ENABLED = "ENABLED"
    DISABLED = "DISABLED"

    __str__ = str.__str__


StatusS3LogsConfigurationResultOrStr: TypeAlias = Annotated[
    StatusS3LogsConfigurationResult | str, open_enum_validator(StatusS3LogsConfigurationResult)
]
