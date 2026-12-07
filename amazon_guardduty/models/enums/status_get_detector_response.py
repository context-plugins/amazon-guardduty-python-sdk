from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusGetDetectorResponse(str, Enum):
    """The detector status."""

    ENABLED = "ENABLED"
    DISABLED = "DISABLED"

    __str__ = str.__str__


StatusGetDetectorResponseOrStr: TypeAlias = Annotated[
    StatusGetDetectorResponse | str, open_enum_validator(StatusGetDetectorResponse)
]
