from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DetectorTrustedentitysetRequestUpdateTrustedEntitySet(SdkBaseModel):
    name: Optional[str] = Field(default=UNSET, alias="Name")
    """A user-friendly name to identify the trusted entity set. The name of your list can include lowercase letters,
    uppercase letters, numbers, dash (-), and underscore (_)."""

    location: Optional[str] = Field(default=UNSET, alias="Location")
    """The URI of the file that contains the trusted entity set."""

    expected_bucket_owner: Optional[str] = Field(default=UNSET, alias="ExpectedBucketOwner")
    """The Amazon Web Services account ID that owns the Amazon S3 bucket specified in the location parameter."""

    activate: Optional[bool] = Field(default=UNSET, alias="Activate")
    """A boolean value that indicates whether GuardDuty is to start using this updated trusted entity set. After you
    update an entity set, you will need to activate it again. It might take up to 15 minutes for the updated entity set
    to be effective."""


class DetectorTrustedentitysetRequestUpdateTrustedEntitySetDict(TypedDict):
    name: NotRequired[str]
    location: NotRequired[str]
    expected_bucket_owner: NotRequired[str]
    activate: NotRequired[bool]
