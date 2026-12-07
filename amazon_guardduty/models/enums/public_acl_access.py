from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class PublicAclAccess(str, Enum):
    """Indicates whether or not there is a setting that allows public access to the Amazon S3 buckets through access
    control lists (ACLs)."""

    BLOCKED = "BLOCKED"
    ALLOWED = "ALLOWED"

    __str__ = str.__str__


PublicAclAccessOrStr: TypeAlias = Annotated[PublicAclAccess | str, open_enum_validator(PublicAclAccess)]
