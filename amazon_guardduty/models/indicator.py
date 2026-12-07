from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.key import KeyOrStr


class Indicator(SdkBaseModel):
    key: KeyOrStr = Field(alias="Key")
    """Specific indicator keys observed in the attack sequence. For description of the valid values for key, see Attack
    sequence finding details in the Amazon GuardDuty User Guide."""

    values: Optional[list[str]] = Field(default=UNSET, alias="Values")
    """Values associated with each indicator key. For example, if the indicator key is SUSPICIOUS_NETWORK, then the
    value will be the name of the network. If the indicator key is ATTACK_TACTIC, then the value will be one of the
    MITRE tactics."""

    title: Optional[str] = Field(default=UNSET, alias="Title")
    """Title describing the indicator."""


class IndicatorDict(TypedDict):
    key: KeyOrStr
    values: NotRequired[list[str]]
    title: NotRequired[str]
