from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .bedrock_guardrail import BedrockGuardrail, BedrockGuardrailDict
from .content_policy_filter import ContentPolicyFilter, ContentPolicyFilterDict
from .enums.guardrail_action import GuardrailActionOrStr
from .enums.guardrail_source import GuardrailSourceOrStr


class BedrockGuardrailDetails(SdkBaseModel):
    guardrail_arn: Optional[str] = Field(default=UNSET, alias="GuardrailArn")
    """The ARN of the Bedrock guardrail. This field is deprecated. Use the guardrails list instead."""

    guardrail_version: Optional[str] = Field(default=UNSET, alias="GuardrailVersion")
    """The version of the Bedrock guardrail. This field is deprecated. Use the guardrails list instead."""

    guardrails: Optional[list[BedrockGuardrail]] = Field(default=UNSET, alias="Guardrails")
    """The list of Bedrock guardrails associated with the finding."""

    guardrail_action: Optional[GuardrailActionOrStr] = Field(default=UNSET, alias="GuardrailAction")
    """Indicates whether the guardrail intervened or not."""

    guardrail_source: Optional[GuardrailSourceOrStr] = Field(default=UNSET, alias="GuardrailSource")
    """Indicates whether the guardrail was applied on the input or output of the model invocation."""

    content_policy_filters: Optional[list[ContentPolicyFilter]] = Field(default=UNSET, alias="ContentPolicyFilters")
    """The list of content policy filters that matched during the guardrail evaluation."""


class BedrockGuardrailDetailsDict(TypedDict):
    guardrail_arn: NotRequired[str]
    guardrail_version: NotRequired[str]
    guardrails: NotRequired[list[BedrockGuardrailDict]]
    guardrail_action: NotRequired[GuardrailActionOrStr]
    guardrail_source: NotRequired[GuardrailSourceOrStr]
    content_policy_filters: NotRequired[list[ContentPolicyFilterDict]]
