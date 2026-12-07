from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class GuardrailAction(str, Enum):
    """Indicates whether the guardrail intervened or not."""

    GUARDRAIL_INTERVENED = "GUARDRAIL_INTERVENED"
    NONE = "NONE"

    __str__ = str.__str__


GuardrailActionOrStr: TypeAlias = Annotated[GuardrailAction | str, open_enum_validator(GuardrailAction)]
