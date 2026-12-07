from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ScanResult(str, Enum):
    """An enum value representing possible scan results."""

    CLEAN = "CLEAN"
    INFECTED = "INFECTED"

    __str__ = str.__str__


ScanResultOrStr: TypeAlias = Annotated[ScanResult | str, open_enum_validator(ScanResult)]
