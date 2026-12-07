from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusMemberFeaturesConfiguration(str, Enum):
    """The status of the feature."""

    ENABLED = "ENABLED"
    DISABLED = "DISABLED"

    __str__ = str.__str__


StatusMemberFeaturesConfigurationOrStr: TypeAlias = Annotated[
    StatusMemberFeaturesConfiguration | str, open_enum_validator(StatusMemberFeaturesConfiguration)
]
