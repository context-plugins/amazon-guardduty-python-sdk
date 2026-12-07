from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class NameAmazonGuardDutyCustomDetectionRuleApi(str, Enum):
    """The name of the field to filter by."""

    NAME = "name"
    DESCRIPTION = "description"
    DATA_SOURCE = "dataSource"
    SEVERITY = "severity"
    TACTIC = "tactic"
    TECHNIQUE = "technique"
    SERVICE = "service"

    __str__ = str.__str__


NameAmazonGuardDutyCustomDetectionRuleApiOrStr: TypeAlias = Annotated[
    NameAmazonGuardDutyCustomDetectionRuleApi | str, open_enum_validator(NameAmazonGuardDutyCustomDetectionRuleApi)
]
