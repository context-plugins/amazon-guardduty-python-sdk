from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class GuardrailSource(str, Enum):
    """Indicates whether the guardrail was applied on the input or output of the model invocation."""

    INPUT = "INPUT"
    OUTPUT = "OUTPUT"

    __str__ = str.__str__


GuardrailSourceOrStr: TypeAlias = Annotated[GuardrailSource | str, open_enum_validator(GuardrailSource)]
