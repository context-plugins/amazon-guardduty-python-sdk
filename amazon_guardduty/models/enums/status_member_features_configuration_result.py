from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusMemberFeaturesConfigurationResult(str, Enum):
    """Indicates the status of the feature that is enabled for the detector."""

    ENABLED = "ENABLED"
    DISABLED = "DISABLED"

    __str__ = str.__str__


StatusMemberFeaturesConfigurationResultOrStr: TypeAlias = Annotated[
    StatusMemberFeaturesConfigurationResult | str, open_enum_validator(StatusMemberFeaturesConfigurationResult)
]
