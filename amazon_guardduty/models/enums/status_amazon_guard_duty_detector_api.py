from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusAmazonGuardDutyDetectorApi(str, Enum):
    """Describes whether CloudTrail is enabled as a data source for the detector."""

    ENABLED = "ENABLED"
    DISABLED = "DISABLED"

    __str__ = str.__str__


StatusAmazonGuardDutyDetectorApiOrStr: TypeAlias = Annotated[
    StatusAmazonGuardDutyDetectorApi | str, open_enum_validator(StatusAmazonGuardDutyDetectorApi)
]
