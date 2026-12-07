from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class PublicReadAccess(str, Enum):
    """Indicates whether or not the public read access is allowed for an Amazon S3 bucket."""

    BLOCKED = "BLOCKED"
    ALLOWED = "ALLOWED"

    __str__ = str.__str__


PublicReadAccessOrStr: TypeAlias = Annotated[PublicReadAccess | str, open_enum_validator(PublicReadAccess)]
