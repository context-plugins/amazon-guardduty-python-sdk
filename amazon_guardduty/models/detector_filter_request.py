from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.action_detector_filter_request import ActionDetectorFilterRequestOrStr
from .finding_criteria import FindingCriteria, FindingCriteriaDict


class DetectorFilterRequest(SdkBaseModel):
    name: str = Field(alias="Name")
    """The name of the filter. Valid characters include period (.), underscore (_), dash (-), and alphanumeric
    characters. A whitespace is considered to be an invalid character."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """The description of the filter. Valid characters include alphanumeric characters, and special characters such as
    hyphen, period, colon, underscore, parentheses ({ }, [ ], and ( )), forward slash, horizontal tab, vertical tab,
    newline, form feed, return, and whitespace."""

    action: Optional[ActionDetectorFilterRequestOrStr] = Field(default=UNSET, alias="Action")
    """Specifies the action that is to be applied to the findings that match the filter. Default: NOOP"""

    rank: Optional[int] = Field(default=UNSET, alias="Rank")
    """Specifies the position of the filter in the list of current filters. Also specifies the order in which this
    filter is applied to the findings."""

    finding_criteria: FindingCriteria = Field(alias="FindingCriteria")
    client_token: Optional[str] = Field(default=UNSET, alias="ClientToken")
    """The idempotency token for the create request."""

    tags: Optional[dict[str, str]] = Field(default=UNSET, alias="Tags")
    """The tags to be added to a new filter resource."""


class DetectorFilterRequestDict(TypedDict):
    name: str
    description: NotRequired[str]
    action: NotRequired[ActionDetectorFilterRequestOrStr]
    rank: NotRequired[int]
    finding_criteria: FindingCriteriaDict
    client_token: NotRequired[str]
    tags: NotRequired[dict[str, str]]
