from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.profile_subtype import ProfileSubtypeOrStr
from .enums.profile_type import ProfileTypeOrStr
from .observations import Observations, ObservationsDict


class AnomalyObject(SdkBaseModel):
    profile_type: Optional[ProfileTypeOrStr] = Field(default=UNSET, alias="ProfileType")
    """The type of behavior of the profile."""

    profile_subtype: Optional[ProfileSubtypeOrStr] = Field(default=UNSET, alias="ProfileSubtype")
    """The frequency of the anomaly."""

    observations: Optional[Observations] = Field(default=UNSET, alias="Observations")


class AnomalyObjectDict(TypedDict):
    profile_type: NotRequired[ProfileTypeOrStr]
    profile_subtype: NotRequired[ProfileSubtypeOrStr]
    observations: NotRequired[ObservationsDict]
