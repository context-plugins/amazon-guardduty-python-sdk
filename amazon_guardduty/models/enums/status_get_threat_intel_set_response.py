from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusGetThreatIntelSetResponse(str, Enum):
    """The status of threatIntelSet file uploaded."""

    INACTIVE = "INACTIVE"
    ACTIVATING = "ACTIVATING"
    ACTIVE = "ACTIVE"
    DEACTIVATING = "DEACTIVATING"
    ERROR = "ERROR"
    DELETE_PENDING = "DELETE_PENDING"
    DELETED = "DELETED"

    __str__ = str.__str__


StatusGetThreatIntelSetResponseOrStr: TypeAlias = Annotated[
    StatusGetThreatIntelSetResponse | str, open_enum_validator(StatusGetThreatIntelSetResponse)
]
