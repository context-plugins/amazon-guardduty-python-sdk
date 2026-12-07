from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ScanResultStatus(str, Enum):
    """Status indicating whether threats were found for a completed scan."""

    NO_THREATS_FOUND = "NO_THREATS_FOUND"
    THREATS_FOUND = "THREATS_FOUND"

    __str__ = str.__str__


ScanResultStatusOrStr: TypeAlias = Annotated[ScanResultStatus | str, open_enum_validator(ScanResultStatus)]
