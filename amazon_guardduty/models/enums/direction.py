from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Direction(str, Enum):
    """The direction in which the network traffic is flowing."""

    INBOUND = "INBOUND"
    OUTBOUND = "OUTBOUND"

    __str__ = str.__str__


DirectionOrStr: TypeAlias = Annotated[Direction | str, open_enum_validator(Direction)]
