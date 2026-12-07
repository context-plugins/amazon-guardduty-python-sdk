from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class FindingPublishingFrequencyDetectorRequestUpdateDetector(str, Enum):
    """An enum value that specifies how frequently findings are exported, such as to CloudWatch Events."""

    FIFTEEN_MINUTES = "FIFTEEN_MINUTES"
    ONE_HOUR = "ONE_HOUR"
    SIX_HOURS = "SIX_HOURS"

    __str__ = str.__str__


FindingPublishingFrequencyDetectorRequestUpdateDetectorOrStr: TypeAlias = Annotated[
    FindingPublishingFrequencyDetectorRequestUpdateDetector | str,
    open_enum_validator(FindingPublishingFrequencyDetectorRequestUpdateDetector),
]
