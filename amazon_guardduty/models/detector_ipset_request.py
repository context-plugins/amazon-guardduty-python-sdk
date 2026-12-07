from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.format import FormatOrStr


class DetectorIpsetRequest(SdkBaseModel):
    name: str = Field(alias="Name")
    """The user-friendly name to identify the IPSet. Allowed characters are alphanumeric, whitespace, dash (-), and
    underscores (_)."""

    format: FormatOrStr = Field(alias="Format")
    """The format of the file that contains the IPSet."""

    location: str = Field(alias="Location")
    """The URI of the file that contains the IPSet."""

    activate: bool = Field(alias="Activate")
    """A Boolean value that indicates whether GuardDuty is to start using the uploaded IPSet."""

    client_token: Optional[str] = Field(default=UNSET, alias="ClientToken")
    """The idempotency token for the create request."""

    tags: Optional[dict[str, str]] = Field(default=UNSET, alias="Tags")
    """The tags to be added to a new IP set resource."""

    expected_bucket_owner: Optional[str] = Field(default=UNSET, alias="ExpectedBucketOwner")
    """The Amazon Web Services account ID that owns the Amazon S3 bucket specified in the location parameter."""


class DetectorIpsetRequestDict(TypedDict):
    name: str
    format: FormatOrStr
    location: str
    activate: bool
    client_token: NotRequired[str]
    tags: NotRequired[dict[str, str]]
    expected_bucket_owner: NotRequired[str]
