from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class FindingStatisticType(str, Enum):
    COUNT_BY_SEVERITY = "COUNT_BY_SEVERITY"

    __str__ = str.__str__


FindingStatisticTypeOrStr: TypeAlias = Annotated[FindingStatisticType | str, open_enum_validator(FindingStatisticType)]
