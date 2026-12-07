from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class FindingPublishingFrequencyDetectorRequest(str, Enum):
    """A value that specifies how frequently updated findings are exported."""

    FIFTEEN_MINUTES = "FIFTEEN_MINUTES"
    ONE_HOUR = "ONE_HOUR"
    SIX_HOURS = "SIX_HOURS"

    __str__ = str.__str__


FindingPublishingFrequencyDetectorRequestOrStr: TypeAlias = Annotated[
    FindingPublishingFrequencyDetectorRequest | str, open_enum_validator(FindingPublishingFrequencyDetectorRequest)
]
