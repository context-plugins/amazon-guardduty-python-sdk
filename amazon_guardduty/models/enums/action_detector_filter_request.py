from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ActionDetectorFilterRequest(str, Enum):
    """Specifies the action that is to be applied to the findings that match the filter. Default: NOOP"""

    NOOP = "NOOP"
    ARCHIVE = "ARCHIVE"

    __str__ = str.__str__


ActionDetectorFilterRequestOrStr: TypeAlias = Annotated[
    ActionDetectorFilterRequest | str, open_enum_validator(ActionDetectorFilterRequest)
]
