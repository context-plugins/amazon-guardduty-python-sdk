from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.trigger_type import TriggerTypeOrStr


class TriggerDetails(SdkBaseModel):
    guard_duty_finding_id: Optional[str] = Field(default=UNSET, alias="GuardDutyFindingId")
    """The ID of the GuardDuty finding that triggered the malware scan."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """The description of the scan trigger."""

    trigger_type: Optional[TriggerTypeOrStr] = Field(default=UNSET, alias="TriggerType")
    """Specifies the trigger type that started the malware scan."""


class TriggerDetailsDict(TypedDict):
    guard_duty_finding_id: NotRequired[str]
    description: NotRequired[str]
    trigger_type: NotRequired[TriggerTypeOrStr]
