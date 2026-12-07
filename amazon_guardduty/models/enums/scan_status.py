from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ScanStatus(str, Enum):
    """An enum value representing possible scan statuses."""

    RUNNING = "RUNNING"
    COMPLETED = "COMPLETED"
    FAILED = "FAILED"
    SKIPPED = "SKIPPED"

    __str__ = str.__str__


ScanStatusOrStr: TypeAlias = Annotated[ScanStatus | str, open_enum_validator(ScanStatus)]
