from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ActionGetFilterResponse(str, Enum):
    """Specifies the action that is to be applied to the findings that match the filter."""

    NOOP = "NOOP"
    ARCHIVE = "ARCHIVE"

    __str__ = str.__str__


ActionGetFilterResponseOrStr: TypeAlias = Annotated[
    ActionGetFilterResponse | str, open_enum_validator(ActionGetFilterResponse)
]
