from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.feedback import FeedbackOrStr


class DetectorFindingsFeedbackRequest(SdkBaseModel):
    finding_ids: list[str] = Field(alias="FindingIds")
    """The IDs of the findings that you want to mark as useful or not useful."""

    feedback: FeedbackOrStr = Field(alias="Feedback")
    """The feedback for the finding."""

    comments: Optional[str] = Field(default=UNSET, alias="Comments")
    """Additional feedback about the GuardDuty findings."""


class DetectorFindingsFeedbackRequestDict(TypedDict):
    finding_ids: list[str]
    feedback: FeedbackOrStr
    comments: NotRequired[str]
