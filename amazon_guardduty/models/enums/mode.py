from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Mode(str, Enum):
    """The rule execution mode. Valid values: LIVE | DRY_RUN."""

    LIVE = "LIVE"
    DRY_RUN = "DRY_RUN"

    __str__ = str.__str__


ModeOrStr: TypeAlias = Annotated[Mode | str, open_enum_validator(Mode)]
