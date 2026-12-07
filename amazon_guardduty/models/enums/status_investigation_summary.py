from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusInvestigationSummary(str, Enum):
    """The current status of the investigation."""

    RUNNING = "RUNNING"
    COMPLETED = "COMPLETED"
    FAILED = "FAILED"

    __str__ = str.__str__


StatusInvestigationSummaryOrStr: TypeAlias = Annotated[
    StatusInvestigationSummary | str, open_enum_validator(StatusInvestigationSummary)
]
