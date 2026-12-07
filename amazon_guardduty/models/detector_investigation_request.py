from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DetectorInvestigationRequest(SdkBaseModel):
    trigger_prompt: str = Field(alias="TriggerPrompt")
    """A natural-language description of what to investigate. For example: "Investigate finding
    1ab2c3d4e5f6a7b8c9d0e1f2a3b4c5d6 in account 123456789012" "Analyze findings in account with id 123456789012"
    "Analyze findings in my organization"
    """

    client_token: Optional[str] = Field(default=UNSET, alias="ClientToken")
    """The idempotency token for the create request."""


class DetectorInvestigationRequestDict(TypedDict):
    trigger_prompt: str
    client_token: NotRequired[str]
