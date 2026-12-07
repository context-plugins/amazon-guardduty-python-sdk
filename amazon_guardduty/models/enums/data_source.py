from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class DataSource(str, Enum):
    """The data source that the rule analyzes."""

    CLOUD_TRAIL_MANAGEMENT_EVENT = "CloudTrailManagementEvent"
    RUNTIME_MONITORING = "RuntimeMonitoring"

    __str__ = str.__str__


DataSourceOrStr: TypeAlias = Annotated[DataSource | str, open_enum_validator(DataSource)]
