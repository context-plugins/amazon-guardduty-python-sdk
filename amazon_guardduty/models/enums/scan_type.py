from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ScanType(str, Enum):
    """Specifies the scan type that invoked the malware scan."""

    GUARDDUTY_INITIATED = "GUARDDUTY_INITIATED"
    ON_DEMAND = "ON_DEMAND"

    __str__ = str.__str__


ScanTypeOrStr: TypeAlias = Annotated[ScanType | str, open_enum_validator(ScanType)]
