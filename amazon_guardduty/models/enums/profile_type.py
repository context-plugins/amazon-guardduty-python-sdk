from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ProfileType(str, Enum):
    """The type of behavior of the profile."""

    FREQUENCY = "FREQUENCY"
    VOLUME = "VOLUME"

    __str__ = str.__str__


ProfileTypeOrStr: TypeAlias = Annotated[ProfileType | str, open_enum_validator(ProfileType)]
