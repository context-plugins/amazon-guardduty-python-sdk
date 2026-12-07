from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class PublicPolicyAccess(str, Enum):
    """Indicates whether or not there is a setting that allows public access to the Amazon S3 bucket policy."""

    BLOCKED = "BLOCKED"
    ALLOWED = "ALLOWED"

    __str__ = str.__str__


PublicPolicyAccessOrStr: TypeAlias = Annotated[PublicPolicyAccess | str, open_enum_validator(PublicPolicyAccess)]
