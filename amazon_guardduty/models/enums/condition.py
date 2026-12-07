from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Condition(str, Enum):
    """The condition to apply to the filter. For example, EQUALS or CONTAINS."""

    EQUALS = "EQUALS"
    CONTAINS = "CONTAINS"

    __str__ = str.__str__


ConditionOrStr: TypeAlias = Annotated[Condition | str, open_enum_validator(Condition)]
