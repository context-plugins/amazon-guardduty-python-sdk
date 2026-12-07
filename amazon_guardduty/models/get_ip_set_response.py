from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.format import FormatOrStr
from .enums.status_get_ip_set_response import StatusGetIpSetResponseOrStr


class GetIpSetResponse(SdkBaseModel):
    name: str = Field(alias="Name")
    """The user-friendly name for the IPSet."""

    format: FormatOrStr = Field(alias="Format")
    """The format of the file that contains the IPSet."""

    location: str = Field(alias="Location")
    """The URI of the file that contains the IPSet."""

    status: StatusGetIpSetResponseOrStr = Field(alias="Status")
    """The status of IPSet file that was uploaded."""

    tags: Optional[dict[str, str]] = Field(default=UNSET, alias="Tags")
    """The tags of the IPSet resource."""

    expected_bucket_owner: Optional[str] = Field(default=UNSET, alias="ExpectedBucketOwner")
    """The Amazon Web Services account ID that owns the Amazon S3 bucket specified in the location parameter. This field
    appears in the response only if it was provided during IPSet creation or update."""


class GetIpSetResponseDict(TypedDict):
    name: str
    format: FormatOrStr
    location: str
    status: StatusGetIpSetResponseOrStr
    tags: NotRequired[dict[str, str]]
    expected_bucket_owner: NotRequired[str]
