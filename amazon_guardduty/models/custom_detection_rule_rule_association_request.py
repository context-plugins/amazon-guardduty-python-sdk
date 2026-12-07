from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.mode import ModeOrStr


class CustomDetectionRuleRuleAssociationRequest(SdkBaseModel):
    mode: ModeOrStr = Field(alias="Mode")
    """The rule execution mode. Valid values: LIVE | DRY_RUN."""


class CustomDetectionRuleRuleAssociationRequestDict(TypedDict):
    mode: ModeOrStr
