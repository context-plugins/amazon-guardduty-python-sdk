from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class RiskLevelInvestigationSummary(str, Enum):
    """The assessed risk level of the investigated threat."""

    INFO = "Info"
    LOW = "Low"
    MEDIUM = "Medium"
    HIGH = "High"
    CRITICAL = "Critical"

    __str__ = str.__str__


RiskLevelInvestigationSummaryOrStr: TypeAlias = Annotated[
    RiskLevelInvestigationSummary | str, open_enum_validator(RiskLevelInvestigationSummary)
]
