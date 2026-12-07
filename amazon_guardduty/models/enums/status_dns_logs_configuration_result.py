from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusDnsLogsConfigurationResult(str, Enum):
    """Denotes whether DNS logs is enabled as a data source."""

    ENABLED = "ENABLED"
    DISABLED = "DISABLED"

    __str__ = str.__str__


StatusDnsLogsConfigurationResultOrStr: TypeAlias = Annotated[
    StatusDnsLogsConfigurationResult | str, open_enum_validator(StatusDnsLogsConfigurationResult)
]
