from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class GuardrailActionBedrockGuardrailResource(str, Enum):
    """Indicates whether the guardrail intervened during the model invocation."""

    GUARDRAIL_INTERVENED = "GUARDRAIL_INTERVENED"
    NONE = "NONE"

    __str__ = str.__str__


GuardrailActionBedrockGuardrailResourceOrStr: TypeAlias = Annotated[
    GuardrailActionBedrockGuardrailResource | str, open_enum_validator(GuardrailActionBedrockGuardrailResource)
]
