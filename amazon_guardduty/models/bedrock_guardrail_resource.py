from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.guardrail_action_bedrock_guardrail_resource import GuardrailActionBedrockGuardrailResourceOrStr
from .enums.guardrail_source import GuardrailSourceOrStr


class BedrockGuardrailResource(SdkBaseModel):
    version: Optional[str] = Field(default=UNSET, alias="Version")
    """The version of the Amazon Bedrock guardrail. Valid values are a numeric version, DRAFT, or ENFORCED."""

    guardrail_action: Optional[GuardrailActionBedrockGuardrailResourceOrStr] = Field(
        default=UNSET, alias="GuardrailAction"
    )
    """Indicates whether the guardrail intervened during the model invocation."""

    guardrail_source: Optional[GuardrailSourceOrStr] = Field(default=UNSET, alias="GuardrailSource")
    """Indicates whether the guardrail was applied on the input or output of the model invocation."""


class BedrockGuardrailResourceDict(TypedDict):
    version: NotRequired[str]
    guardrail_action: NotRequired[GuardrailActionBedrockGuardrailResourceOrStr]
    guardrail_source: NotRequired[GuardrailSourceOrStr]
