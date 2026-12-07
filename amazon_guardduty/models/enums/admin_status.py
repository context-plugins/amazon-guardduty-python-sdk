from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AdminStatus(str, Enum):
    """Indicates whether the account is enabled as the delegated administrator."""

    ENABLED = "ENABLED"
    DISABLE_IN_PROGRESS = "DISABLE_IN_PROGRESS"

    __str__ = str.__str__


AdminStatusOrStr: TypeAlias = Annotated[AdminStatus | str, open_enum_validator(AdminStatus)]
