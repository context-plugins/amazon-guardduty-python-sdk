from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.mode import ModeOrStr


class AssociationSummary(SdkBaseModel):
    association_id: str = Field(alias="AssociationId")
    """The unique identifier for the association."""

    arn: str = Field(alias="Arn")
    """The Amazon Resource Name (ARN) of the association."""

    rule_id: str = Field(alias="RuleId")
    """The unique identifier for the custom detection rule."""

    mode: ModeOrStr = Field(alias="Mode")
    """The rule execution mode. Valid values: LIVE | DRY_RUN."""

    created_at: RFC3339DateTime = Field(alias="CreatedAt")
    """The timestamp when the association was created."""

    updated_at: RFC3339DateTime = Field(alias="UpdatedAt")
    """The timestamp when the association was last updated."""

    expires_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="ExpiresAt")
    """The timestamp when the association expires."""


class AssociationSummaryDict(TypedDict):
    association_id: str
    arn: str
    rule_id: str
    mode: ModeOrStr
    created_at: RFC3339DateTime
    updated_at: RFC3339DateTime
    expires_at: NotRequired[RFC3339DateTime]
