from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class OrderByAmazonGuardDutyInvestigationApi(str, Enum):
    """The order in which the sorted results are to be displayed."""

    ASC = "ASC"
    DESC = "DESC"

    __str__ = str.__str__


OrderByAmazonGuardDutyInvestigationApiOrStr: TypeAlias = Annotated[
    OrderByAmazonGuardDutyInvestigationApi | str, open_enum_validator(OrderByAmazonGuardDutyInvestigationApi)
]
