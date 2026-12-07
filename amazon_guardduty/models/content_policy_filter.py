from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.action_content_policy_filter import ActionContentPolicyFilterOrStr
from .enums.confidence import ConfidenceOrStr
from .enums.type import TypeOrStr


class ContentPolicyFilter(SdkBaseModel):
    type_: Optional[TypeOrStr] = Field(default=UNSET, alias="Type")
    """The type of content that was filtered by the guardrail."""

    confidence: Optional[ConfidenceOrStr] = Field(default=UNSET, alias="Confidence")
    """The confidence level that the content matched the filter."""

    action: Optional[ActionContentPolicyFilterOrStr] = Field(default=UNSET, alias="Action")
    """The action taken by the guardrail filter."""


class ContentPolicyFilterDict(TypedDict):
    type_: NotRequired[TypeOrStr]
    confidence: NotRequired[ConfidenceOrStr]
    action: NotRequired[ActionContentPolicyFilterOrStr]
