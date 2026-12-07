from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class BedrockGuardrail(SdkBaseModel):
    arn: Optional[str] = Field(default=UNSET, alias="Arn")
    """The ARN of the Bedrock guardrail."""

    version: Optional[str] = Field(default=UNSET, alias="Version")
    """The version of the Bedrock guardrail."""


class BedrockGuardrailDict(TypedDict):
    arn: NotRequired[str]
    version: NotRequired[str]
