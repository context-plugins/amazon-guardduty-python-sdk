from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusAmazonGuardDutyThreatentitysetApi(str, Enum):
    """The status of the associated threat entity set."""

    INACTIVE = "INACTIVE"
    ACTIVATING = "ACTIVATING"
    ACTIVE = "ACTIVE"
    DEACTIVATING = "DEACTIVATING"
    ERROR = "ERROR"
    DELETE_PENDING = "DELETE_PENDING"
    DELETED = "DELETED"

    __str__ = str.__str__


StatusAmazonGuardDutyThreatentitysetApiOrStr: TypeAlias = Annotated[
    StatusAmazonGuardDutyThreatentitysetApi | str, open_enum_validator(StatusAmazonGuardDutyThreatentitysetApi)
]
