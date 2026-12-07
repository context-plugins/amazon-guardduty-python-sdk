from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.mode import ModeOrStr


class CustomDetectionRuleAssociationRequest(SdkBaseModel):
    rule_id: str = Field(alias="RuleId")
    """The unique identifier for the custom detection rule."""

    mode: ModeOrStr = Field(alias="Mode")
    """The rule execution mode. Valid values: LIVE | DRY_RUN."""

    client_token: Optional[str] = Field(default=UNSET, alias="ClientToken")
    """A unique, case-sensitive identifier to ensure that the operation completes no more than one time. Maximum 64
    characters."""

    tags: Optional[dict[str, str]] = Field(default=UNSET, alias="Tags")
    """The tags to be added to the new custom detection rule association resource."""


class CustomDetectionRuleAssociationRequestDict(TypedDict):
    rule_id: str
    mode: ModeOrStr
    client_token: NotRequired[str]
    tags: NotRequired[dict[str, str]]
