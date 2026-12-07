from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Confidence(str, Enum):
    """The confidence level that the content matched the filter."""

    HIGH = "HIGH"
    MEDIUM = "MEDIUM"
    LOW = "LOW"
    NONE = "NONE"

    __str__ = str.__str__


ConfidenceOrStr: TypeAlias = Annotated[Confidence | str, open_enum_validator(Confidence)]
