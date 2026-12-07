from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TriggerType(str, Enum):
    """Specifies the trigger type that started the malware scan."""

    BACKUP = "BACKUP"
    GUARDDUTY = "GUARDDUTY"

    __str__ = str.__str__


TriggerTypeOrStr: TypeAlias = Annotated[TriggerType | str, open_enum_validator(TriggerType)]
