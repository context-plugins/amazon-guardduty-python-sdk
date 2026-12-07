from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusFlowLogsConfigurationResult(str, Enum):
    """Denotes whether VPC flow logs is enabled as a data source."""

    ENABLED = "ENABLED"
    DISABLED = "DISABLED"

    __str__ = str.__str__


StatusFlowLogsConfigurationResultOrStr: TypeAlias = Annotated[
    StatusFlowLogsConfigurationResult | str, open_enum_validator(StatusFlowLogsConfigurationResult)
]
