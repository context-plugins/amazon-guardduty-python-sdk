from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.scan_result import ScanResultOrStr


class ScanResultDetails(SdkBaseModel):
    scan_result: Optional[ScanResultOrStr] = Field(default=UNSET, alias="ScanResult")
    """An enum value representing possible scan results."""


class ScanResultDetailsDict(TypedDict):
    scan_result: NotRequired[ScanResultOrStr]
