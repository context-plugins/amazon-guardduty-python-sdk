from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Source(str, Enum):
    """The source that detected this threat."""

    AMAZON = "AMAZON"
    BITDEFENDER = "BITDEFENDER"

    __str__ = str.__str__


SourceOrStr: TypeAlias = Annotated[Source | str, open_enum_validator(Source)]
