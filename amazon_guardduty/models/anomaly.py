from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .anomaly_unusual import AnomalyUnusual, AnomalyUnusualDict


class Anomaly(SdkBaseModel):
    profiles: Optional[dict[str, Any]] = Field(default=UNSET, alias="Profiles")
    """Information about the types of profiles."""

    unusual: Optional[AnomalyUnusual] = Field(default=UNSET, alias="Unusual")


class AnomalyDict(TypedDict):
    profiles: NotRequired[dict[str, Any]]
    unusual: NotRequired[AnomalyUnusualDict]
