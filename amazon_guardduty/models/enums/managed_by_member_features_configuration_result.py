from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ManagedByMemberFeaturesConfigurationResult(str, Enum):
    """Indicates what manages the feature. A value of GUARDDUTY_POLICY means a GuardDuty policy manages the feature."""

    GUARDDUTY_POLICY = "GUARDDUTY_POLICY"

    __str__ = str.__str__


ManagedByMemberFeaturesConfigurationResultOrStr: TypeAlias = Annotated[
    ManagedByMemberFeaturesConfigurationResult | str, open_enum_validator(ManagedByMemberFeaturesConfigurationResult)
]
