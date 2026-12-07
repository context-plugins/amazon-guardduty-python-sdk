from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ActionContentPolicyFilter(str, Enum):
    """The action taken by the guardrail filter."""

    BLOCKED = "BLOCKED"
    NONE = "NONE"

    __str__ = str.__str__


ActionContentPolicyFilterOrStr: TypeAlias = Annotated[
    ActionContentPolicyFilter | str, open_enum_validator(ActionContentPolicyFilter)
]
