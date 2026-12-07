from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class PublicBucketRestrictBehavior(str, Enum):
    """Indicates whether or not there is a setting that restricts access to the bucket with specified policies."""

    RESTRICTED = "RESTRICTED"
    NOT_RESTRICTED = "NOT_RESTRICTED"

    __str__ = str.__str__


PublicBucketRestrictBehaviorOrStr: TypeAlias = Annotated[
    PublicBucketRestrictBehavior | str, open_enum_validator(PublicBucketRestrictBehavior)
]
