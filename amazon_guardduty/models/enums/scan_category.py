from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ScanCategory(str, Enum):
    """The category of the malware scan."""

    FULL_SCAN = "FULL_SCAN"
    INCREMENTAL_SCAN = "INCREMENTAL_SCAN"

    __str__ = str.__str__


ScanCategoryOrStr: TypeAlias = Annotated[ScanCategory | str, open_enum_validator(ScanCategory)]
