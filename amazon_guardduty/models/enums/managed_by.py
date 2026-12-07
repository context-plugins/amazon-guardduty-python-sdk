from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ManagedBy(str, Enum):
    """Indicates what manages the additional configuration. A value of GUARDDUTY_POLICY means a GuardDuty policy manages
    the additional configuration."""

    GUARDDUTY_POLICY = "GUARDDUTY_POLICY"

    __str__ = str.__str__


ManagedByOrStr: TypeAlias = Annotated[ManagedBy | str, open_enum_validator(ManagedBy)]
