from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class PublicWriteAccess(str, Enum):
    """Indicates whether or not the public write access is allowed for an Amazon S3 bucket."""

    BLOCKED = "BLOCKED"
    ALLOWED = "ALLOWED"

    __str__ = str.__str__


PublicWriteAccessOrStr: TypeAlias = Annotated[PublicWriteAccess | str, open_enum_validator(PublicWriteAccess)]
