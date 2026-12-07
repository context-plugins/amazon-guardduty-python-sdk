from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusAmazonGuardDutyTrustedentitysetApi(str, Enum):
    """The status of the associated trusted entity set."""

    INACTIVE = "INACTIVE"
    ACTIVATING = "ACTIVATING"
    ACTIVE = "ACTIVE"
    DEACTIVATING = "DEACTIVATING"
    ERROR = "ERROR"
    DELETE_PENDING = "DELETE_PENDING"
    DELETED = "DELETED"

    __str__ = str.__str__


StatusAmazonGuardDutyTrustedentitysetApiOrStr: TypeAlias = Annotated[
    StatusAmazonGuardDutyTrustedentitysetApi | str, open_enum_validator(StatusAmazonGuardDutyTrustedentitysetApi)
]
