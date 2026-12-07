from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.format_amazon_guard_duty_threatentityset_api import FormatAmazonGuardDutyThreatentitysetApiOrStr
from .enums.status_amazon_guard_duty_threatentityset_api import StatusAmazonGuardDutyThreatentitysetApiOrStr


class GetThreatEntitySetResponse(SdkBaseModel):
    name: str = Field(alias="Name")
    """The name of the threat entity set associated with the specified threatEntitySetId."""

    format: FormatAmazonGuardDutyThreatentitysetApiOrStr = Field(alias="Format")
    """The format of the file that contains the threat entity set."""

    location: str = Field(alias="Location")
    """The URI of the file that contains the threat entity set."""

    expected_bucket_owner: Optional[str] = Field(default=UNSET, alias="ExpectedBucketOwner")
    """The Amazon Web Services account ID that owns the Amazon S3 bucket specified in the location parameter."""

    status: StatusAmazonGuardDutyThreatentitysetApiOrStr = Field(alias="Status")
    """The status of the associated threat entity set."""

    tags: Optional[dict[str, str]] = Field(default=UNSET, alias="Tags")
    """The tags associated with the threat entity set resource."""

    created_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreatedAt")
    """The timestamp when the associated threat entity set was created."""

    updated_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="UpdatedAt")
    """The timestamp when the associated threat entity set was updated."""

    error_details: Optional[str] = Field(default=UNSET, alias="ErrorDetails")
    """The error details when the status is shown as ERROR."""


class GetThreatEntitySetResponseDict(TypedDict):
    name: str
    format: FormatAmazonGuardDutyThreatentitysetApiOrStr
    location: str
    expected_bucket_owner: NotRequired[str]
    status: StatusAmazonGuardDutyThreatentitysetApiOrStr
    tags: NotRequired[dict[str, str]]
    created_at: NotRequired[RFC3339DateTime]
    updated_at: NotRequired[RFC3339DateTime]
    error_details: NotRequired[str]
