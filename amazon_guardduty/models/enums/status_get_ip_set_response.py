from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusGetIpSetResponse(str, Enum):
    """The status of IPSet file that was uploaded."""

    INACTIVE = "INACTIVE"
    ACTIVATING = "ACTIVATING"
    ACTIVE = "ACTIVE"
    DEACTIVATING = "DEACTIVATING"
    ERROR = "ERROR"
    DELETE_PENDING = "DELETE_PENDING"
    DELETED = "DELETED"

    __str__ = str.__str__


StatusGetIpSetResponseOrStr: TypeAlias = Annotated[
    StatusGetIpSetResponse | str, open_enum_validator(StatusGetIpSetResponse)
]
