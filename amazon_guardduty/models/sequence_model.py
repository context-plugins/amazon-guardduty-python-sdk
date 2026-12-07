from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .actor import Actor, ActorDict
from .indicator import Indicator, IndicatorDict
from .network_endpoint import NetworkEndpoint, NetworkEndpointDict
from .resource_v2 import ResourceV2, ResourceV2Dict
from .signal import Signal, SignalDict


class SequenceModel(SdkBaseModel):
    uid: str = Field(alias="Uid")
    """Unique identifier of the attack sequence."""

    description: str = Field(alias="Description")
    """Description of the attack sequence."""

    actors: Optional[list[Actor]] = Field(default=UNSET, alias="Actors")
    """Contains information about the actors involved in the attack sequence."""

    resources: Optional[list[ResourceV2]] = Field(default=UNSET, alias="Resources")
    """Contains information about the resources involved in the attack sequence."""

    endpoints: Optional[list[NetworkEndpoint]] = Field(default=UNSET, alias="Endpoints")
    """Contains information about the network endpoints that were used in the attack sequence."""

    signals: list[Signal] = Field(alias="Signals")
    """Contains information about the signals involved in the attack sequence."""

    sequence_indicators: Optional[list[Indicator]] = Field(default=UNSET, alias="SequenceIndicators")
    """Contains information about the indicators observed in the attack sequence."""

    additional_sequence_types: Optional[list[str]] = Field(default=UNSET, alias="AdditionalSequenceTypes")
    """Additional types of sequences that may be associated with the attack sequence finding, providing further context
    about the nature of the detected threat."""


class SequenceModelDict(TypedDict):
    uid: str
    description: str
    actors: NotRequired[list[ActorDict]]
    resources: NotRequired[list[ResourceV2Dict]]
    endpoints: NotRequired[list[NetworkEndpointDict]]
    signals: list[SignalDict]
    sequence_indicators: NotRequired[list[IndicatorDict]]
    additional_sequence_types: NotRequired[list[str]]
