from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusListCustomDetectionRuleOrgConfigurations(str, Enum):
    ACTIVE = "ACTIVE"
    PROCESSING = "PROCESSING"
    FAILED = "FAILED"

    __str__ = str.__str__


StatusListCustomDetectionRuleOrgConfigurationsOrStr: TypeAlias = Annotated[
    StatusListCustomDetectionRuleOrgConfigurations | str,
    open_enum_validator(StatusListCustomDetectionRuleOrgConfigurations),
]
