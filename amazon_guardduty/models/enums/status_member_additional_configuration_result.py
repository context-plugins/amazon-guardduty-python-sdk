from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusMemberAdditionalConfigurationResult(str, Enum):
    """Indicates the status of the additional configuration that is set for the member account."""

    ENABLED = "ENABLED"
    DISABLED = "DISABLED"

    __str__ = str.__str__


StatusMemberAdditionalConfigurationResultOrStr: TypeAlias = Annotated[
    StatusMemberAdditionalConfigurationResult | str, open_enum_validator(StatusMemberAdditionalConfigurationResult)
]
