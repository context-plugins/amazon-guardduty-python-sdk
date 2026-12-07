from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusVariantOvrfnh(str, Enum):
    """The status of the feature."""

    ENABLED = "ENABLED"
    DISABLED = "DISABLED"

    __str__ = str.__str__


StatusVariantOvrfnhOrStr: TypeAlias = Annotated[StatusVariantOvrfnh | str, open_enum_validator(StatusVariantOvrfnh)]
