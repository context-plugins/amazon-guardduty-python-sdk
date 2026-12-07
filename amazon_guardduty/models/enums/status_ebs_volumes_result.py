from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusEbsVolumesResult(str, Enum):
    """Describes whether scanning EBS volumes is enabled as a data source."""

    ENABLED = "ENABLED"
    DISABLED = "DISABLED"

    __str__ = str.__str__


StatusEbsVolumesResultOrStr: TypeAlias = Annotated[
    StatusEbsVolumesResult | str, open_enum_validator(StatusEbsVolumesResult)
]
