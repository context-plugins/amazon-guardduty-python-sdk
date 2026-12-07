from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.format_amazon_guard_duty_threatentityset_api import FormatAmazonGuardDutyThreatentitysetApiOrStr


class DetectorThreatentitysetRequest(SdkBaseModel):
    name: str = Field(alias="Name")
    """A user-friendly name to identify the threat entity set. The name of your list can include lowercase letters,
    uppercase letters, numbers, dash (-), and underscore (_)."""

    format: FormatAmazonGuardDutyThreatentitysetApiOrStr = Field(alias="Format")
    """The format of the file that contains the threat entity set."""

    location: str = Field(alias="Location")
    """The URI of the file that contains the threat entity set. The format of the Location URL must be a valid Amazon S3
    URL format. Invalid URL formats will result in an error, regardless of whether you activate the entity set or not.
    For more information about format of the location URLs, see Format of location URL under Step 2: Adding trusted or
    threat intelligence data in the Amazon GuardDuty User Guide."""

    expected_bucket_owner: Optional[str] = Field(default=UNSET, alias="ExpectedBucketOwner")
    """The Amazon Web Services account ID that owns the Amazon S3 bucket specified in the location parameter."""

    activate: bool = Field(alias="Activate")
    """A boolean value that indicates whether GuardDuty should start using the uploaded threat entity set to generate
    findings."""

    client_token: Optional[str] = Field(default=UNSET, alias="ClientToken")
    """The idempotency token for the create request."""

    tags: Optional[dict[str, str]] = Field(default=UNSET, alias="Tags")
    """The tags to be added to a new threat entity set resource."""


class DetectorThreatentitysetRequestDict(TypedDict):
    name: str
    format: FormatAmazonGuardDutyThreatentitysetApiOrStr
    location: str
    expected_bucket_owner: NotRequired[str]
    activate: bool
    client_token: NotRequired[str]
    tags: NotRequired[dict[str, str]]
