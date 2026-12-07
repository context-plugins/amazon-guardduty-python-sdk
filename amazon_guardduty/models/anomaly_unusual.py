from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .anomaly_object import AnomalyObject, AnomalyObjectDict


class AnomalyUnusual(SdkBaseModel):
    behavior: Optional[dict[str, AnomalyObject]] = Field(default=UNSET, alias="Behavior")
    """The behavior of the anomalous activity that caused GuardDuty to generate the finding."""


class AnomalyUnusualDict(TypedDict):
    behavior: NotRequired[dict[str, AnomalyObjectDict]]
