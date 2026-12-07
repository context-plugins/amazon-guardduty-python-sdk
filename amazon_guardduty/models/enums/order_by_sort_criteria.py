from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class OrderBySortCriteria(str, Enum):
    """The order by which the sorted findings are to be displayed."""

    ASC = "ASC"
    DESC = "DESC"

    __str__ = str.__str__


OrderBySortCriteriaOrStr: TypeAlias = Annotated[OrderBySortCriteria | str, open_enum_validator(OrderBySortCriteria)]
