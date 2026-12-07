from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class FindingPublishingFrequency(str, Enum):
    """The publishing frequency of the finding."""

    FIFTEEN_MINUTES = "FIFTEEN_MINUTES"
    ONE_HOUR = "ONE_HOUR"
    SIX_HOURS = "SIX_HOURS"

    __str__ = str.__str__


FindingPublishingFrequencyOrStr: TypeAlias = Annotated[
    FindingPublishingFrequency | str, open_enum_validator(FindingPublishingFrequency)
]
