from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class OrderByDetectorFindingsStatisticsRequest(str, Enum):
    """Displays the sorted findings in the requested order. The default value of orderBy is DESC. You can use this
    parameter only with the groupBy parameter."""

    ASC = "ASC"
    DESC = "DESC"

    __str__ = str.__str__


OrderByDetectorFindingsStatisticsRequestOrStr: TypeAlias = Annotated[
    OrderByDetectorFindingsStatisticsRequest | str, open_enum_validator(OrderByDetectorFindingsStatisticsRequest)
]
