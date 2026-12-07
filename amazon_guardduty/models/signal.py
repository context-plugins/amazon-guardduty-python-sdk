from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .activity import Activity, ActivityDict
from .enums.type_signal import TypeSignalOrStr
from .indicator import Indicator, IndicatorDict


class Signal(SdkBaseModel):
    uid: str = Field(alias="Uid")
    """The unique identifier of the signal."""

    type_: TypeSignalOrStr = Field(alias="Type")
    """The type of the signal used to identify an attack sequence. Signals can be GuardDuty findings or activities
    observed in data sources that GuardDuty monitors. For more information, see Foundational data sources in the Amazon
    GuardDuty User Guide. A signal type can be one of the valid values listed in this API. Here are the related
    descriptions: FINDING - Individually generated GuardDuty finding. CLOUD_TRAIL - Activity observed from CloudTrail
    logs S3_DATA_EVENTS - Activity observed from CloudTrail data events for S3. Activities associated with this type
    will show up only when you have enabled G"""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """The description of the signal."""

    name: str = Field(alias="Name")
    """The name of the signal. For example, when signal type is FINDING, the signal name is the name of the finding."""

    created_at: RFC3339DateTime = Field(alias="CreatedAt")
    """The timestamp when the first finding or activity related to this signal was observed."""

    updated_at: RFC3339DateTime = Field(alias="UpdatedAt")
    """The timestamp when this signal was last observed."""

    first_seen_at: RFC3339DateTime = Field(alias="FirstSeenAt")
    """The timestamp when the first finding or activity related to this signal was observed."""

    last_seen_at: RFC3339DateTime = Field(alias="LastSeenAt")
    """The timestamp when the last finding or activity related to this signal was observed."""

    severity: Optional[float] = Field(default=UNSET, alias="Severity")
    """The severity associated with the signal. For more information about severity, see Findings severity levels in the
    Amazon GuardDuty User Guide."""

    count: int = Field(alias="Count")
    """The number of times this signal was observed."""

    resource_uids: Optional[list[str]] = Field(default=UNSET, alias="ResourceUids")
    """Information about the unique identifiers of the resources involved in the signal."""

    actor_ids: Optional[list[str]] = Field(default=UNSET, alias="ActorIds")
    """Information about the IDs of the threat actors involved in the signal."""

    endpoint_ids: Optional[list[str]] = Field(default=UNSET, alias="EndpointIds")
    """Information about the endpoint IDs associated with this signal."""

    signal_indicators: Optional[list[Indicator]] = Field(default=UNSET, alias="SignalIndicators")
    """Contains information about the indicators associated with the signals."""

    activities: Optional[list[Activity]] = Field(default=UNSET, alias="Activities")
    """Contains information about the activities, such as API calls, that were observed for this signal."""


class SignalDict(TypedDict):
    uid: str
    type_: TypeSignalOrStr
    description: NotRequired[str]
    name: str
    created_at: RFC3339DateTime
    updated_at: RFC3339DateTime
    first_seen_at: RFC3339DateTime
    last_seen_at: RFC3339DateTime
    severity: NotRequired[float]
    count: int
    resource_uids: NotRequired[list[str]]
    actor_ids: NotRequired[list[str]]
    endpoint_ids: NotRequired[list[str]]
    signal_indicators: NotRequired[list[IndicatorDict]]
    activities: NotRequired[list[ActivityDict]]
