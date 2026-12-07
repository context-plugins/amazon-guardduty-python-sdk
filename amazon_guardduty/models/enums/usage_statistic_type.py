from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class UsageStatisticType(str, Enum):
    """The type of usage statistics to retrieve."""

    SUM_BY_ACCOUNT = "SUM_BY_ACCOUNT"
    SUM_BY_DATA_SOURCE = "SUM_BY_DATA_SOURCE"
    SUM_BY_RESOURCE = "SUM_BY_RESOURCE"
    TOP_RESOURCES = "TOP_RESOURCES"
    SUM_BY_FEATURES = "SUM_BY_FEATURES"
    TOP_ACCOUNTS_BY_FEATURE = "TOP_ACCOUNTS_BY_FEATURE"

    __str__ = str.__str__


UsageStatisticTypeOrStr: TypeAlias = Annotated[UsageStatisticType | str, open_enum_validator(UsageStatisticType)]
