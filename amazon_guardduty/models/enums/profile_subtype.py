from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ProfileSubtype(str, Enum):
    """The frequency of the anomaly."""

    FREQUENT = "FREQUENT"
    INFREQUENT = "INFREQUENT"
    UNSEEN = "UNSEEN"
    RARE = "RARE"
    COUNT = "COUNT"
    AVERAGE = "AVERAGE"

    __str__ = str.__str__


ProfileSubtypeOrStr: TypeAlias = Annotated[ProfileSubtype | str, open_enum_validator(ProfileSubtype)]
