from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class EbsSnapshot(SdkBaseModel):
    device_name: Optional[str] = Field(default=UNSET, alias="DeviceName")
    """The device name of the EBS snapshot that was scanned."""


class EbsSnapshotDict(TypedDict):
    device_name: NotRequired[str]
