from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusMemberAdditionalConfiguration(str, Enum):
    """Status of the additional configuration."""

    ENABLED = "ENABLED"
    DISABLED = "DISABLED"

    __str__ = str.__str__


StatusMemberAdditionalConfigurationOrStr: TypeAlias = Annotated[
    StatusMemberAdditionalConfiguration | str, open_enum_validator(StatusMemberAdditionalConfiguration)
]
