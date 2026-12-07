from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class PublicAclIgnoreBehavior(str, Enum):
    """Indicates whether or not there is a setting that ignores all public access control lists (ACLs) on the Amazon S3
    bucket and the objects that it contains."""

    IGNORED = "IGNORED"
    NOT_IGNORED = "NOT_IGNORED"

    __str__ = str.__str__


PublicAclIgnoreBehaviorOrStr: TypeAlias = Annotated[
    PublicAclIgnoreBehavior | str, open_enum_validator(PublicAclIgnoreBehavior)
]
