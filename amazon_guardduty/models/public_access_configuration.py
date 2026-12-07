from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.public_acl_access import PublicAclAccessOrStr
from .enums.public_acl_ignore_behavior import PublicAclIgnoreBehaviorOrStr
from .enums.public_bucket_restrict_behavior import PublicBucketRestrictBehaviorOrStr
from .enums.public_policy_access import PublicPolicyAccessOrStr


class PublicAccessConfiguration(SdkBaseModel):
    public_acl_access: Optional[PublicAclAccessOrStr] = Field(default=UNSET, alias="PublicAclAccess")
    """Indicates whether or not there is a setting that allows public access to the Amazon S3 buckets through access
    control lists (ACLs)."""

    public_policy_access: Optional[PublicPolicyAccessOrStr] = Field(default=UNSET, alias="PublicPolicyAccess")
    """Indicates whether or not there is a setting that allows public access to the Amazon S3 bucket policy."""

    public_acl_ignore_behavior: Optional[PublicAclIgnoreBehaviorOrStr] = Field(
        default=UNSET, alias="PublicAclIgnoreBehavior"
    )
    """Indicates whether or not there is a setting that ignores all public access control lists (ACLs) on the Amazon S3
    bucket and the objects that it contains."""

    public_bucket_restrict_behavior: Optional[PublicBucketRestrictBehaviorOrStr] = Field(
        default=UNSET, alias="PublicBucketRestrictBehavior"
    )
    """Indicates whether or not there is a setting that restricts access to the bucket with specified policies."""


class PublicAccessConfigurationDict(TypedDict):
    public_acl_access: NotRequired[PublicAclAccessOrStr]
    public_policy_access: NotRequired[PublicPolicyAccessOrStr]
    public_acl_ignore_behavior: NotRequired[PublicAclIgnoreBehaviorOrStr]
    public_bucket_restrict_behavior: NotRequired[PublicBucketRestrictBehaviorOrStr]
