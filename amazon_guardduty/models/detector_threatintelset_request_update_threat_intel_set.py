from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DetectorThreatintelsetRequestUpdateThreatIntelSet(SdkBaseModel):
    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The unique ID that specifies the ThreatIntelSet that you want to update."""

    location: Optional[str] = Field(default=UNSET, alias="Location")
    """The updated URI of the file that contains the ThreateIntelSet."""

    activate: Optional[bool] = Field(default=UNSET, alias="Activate")
    """The updated Boolean value that specifies whether the ThreateIntelSet is active or not."""

    expected_bucket_owner: Optional[str] = Field(default=UNSET, alias="ExpectedBucketOwner")
    """The Amazon Web Services account ID that owns the Amazon S3 bucket specified in the location parameter."""


class DetectorThreatintelsetRequestUpdateThreatIntelSetDict(TypedDict):
    name: NotRequired[str]
    location: NotRequired[str]
    activate: NotRequired[bool]
    expected_bucket_owner: NotRequired[str]
