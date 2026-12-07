from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ModeVariantIicjse(str, Enum):
    """The execution mode of the organization configuration. Valid values: LIVE | DRY_RUN."""

    LIVE = "LIVE"
    DRY_RUN = "DRY_RUN"

    __str__ = str.__str__


ModeVariantIicjseOrStr: TypeAlias = Annotated[ModeVariantIicjse | str, open_enum_validator(ModeVariantIicjse)]
