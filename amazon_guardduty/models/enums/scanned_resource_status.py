from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ScannedResourceStatus(str, Enum):
    """The status of the scanned resource."""

    RUNNING = "RUNNING"
    COMPLETED = "COMPLETED"
    COMPLETED_WITH_ISSUES = "COMPLETED_WITH_ISSUES"
    FAILED = "FAILED"
    SKIPPED = "SKIPPED"

    __str__ = str.__str__


ScannedResourceStatusOrStr: TypeAlias = Annotated[
    ScannedResourceStatus | str, open_enum_validator(ScannedResourceStatus)
]
