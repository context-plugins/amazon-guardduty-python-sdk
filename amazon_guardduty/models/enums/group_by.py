from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class GroupBy(str, Enum):
    """Displays the findings statistics grouped by one of the listed valid values."""

    ACCOUNT = "ACCOUNT"
    DATE = "DATE"
    FINDING_TYPE = "FINDING_TYPE"
    RESOURCE = "RESOURCE"
    SEVERITY = "SEVERITY"

    __str__ = str.__str__


GroupByOrStr: TypeAlias = Annotated[GroupBy | str, open_enum_validator(GroupBy)]
