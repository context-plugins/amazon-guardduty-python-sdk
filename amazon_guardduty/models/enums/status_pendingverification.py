from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusPendingverification(str, Enum):
    """The status of the publishing destination."""

    PENDING_VERIFICATION = "PENDING_VERIFICATION"
    PUBLISHING = "PUBLISHING"
    UNABLE_TO_PUBLISH_FIX_DESTINATION_PROPERTY = "UNABLE_TO_PUBLISH_FIX_DESTINATION_PROPERTY"
    STOPPED = "STOPPED"

    __str__ = str.__str__


StatusPendingverificationOrStr: TypeAlias = Annotated[
    StatusPendingverification | str, open_enum_validator(StatusPendingverification)
]
