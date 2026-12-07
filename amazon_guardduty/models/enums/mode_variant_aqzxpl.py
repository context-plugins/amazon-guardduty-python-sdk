from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ModeVariantAqzxpl(str, Enum):
    LIVE = "LIVE"
    DRY_RUN = "DRY_RUN"

    __str__ = str.__str__


ModeVariantAqzxplOrStr: TypeAlias = Annotated[ModeVariantAqzxpl | str, open_enum_validator(ModeVariantAqzxpl)]
