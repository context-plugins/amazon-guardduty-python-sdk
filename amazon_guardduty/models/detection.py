from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .anomaly import Anomaly, AnomalyDict
from .sequence_model import SequenceModel, SequenceModelDict


class Detection(SdkBaseModel):
    anomaly: Optional[Anomaly] = Field(default=UNSET, alias="Anomaly")
    sequence: Optional[SequenceModel] = Field(default=UNSET, alias="Sequence")


class DetectionDict(TypedDict):
    anomaly: NotRequired[AnomalyDict]
    sequence: NotRequired[SequenceModelDict]
