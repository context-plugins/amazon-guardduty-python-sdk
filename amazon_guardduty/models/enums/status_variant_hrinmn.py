from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusVariantHrinmn(str, Enum):
    """Status of the additional configuration."""

    ENABLED = "ENABLED"
    DISABLED = "DISABLED"

    __str__ = str.__str__


StatusVariantHrinmnOrStr: TypeAlias = Annotated[StatusVariantHrinmn | str, open_enum_validator(StatusVariantHrinmn)]
