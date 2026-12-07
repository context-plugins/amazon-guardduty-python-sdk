from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatisticsType(str, Enum):
    COUNT_BY_RESOURCE_TYPE = "COUNT_BY_RESOURCE_TYPE"
    COUNT_BY_COVERAGE_STATUS = "COUNT_BY_COVERAGE_STATUS"

    __str__ = str.__str__


StatisticsTypeOrStr: TypeAlias = Annotated[StatisticsType | str, open_enum_validator(StatisticsType)]
