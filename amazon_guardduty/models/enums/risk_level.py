from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class RiskLevel(str, Enum):
    """The assessed risk level of the investigated threat. Possible values are Info, Low, Medium, High, and Critical."""

    INFO = "Info"
    LOW = "Low"
    MEDIUM = "Medium"
    HIGH = "High"
    CRITICAL = "Critical"

    __str__ = str.__str__


RiskLevelOrStr: TypeAlias = Annotated[RiskLevel | str, open_enum_validator(RiskLevel)]
