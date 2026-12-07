from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusDetectionRuleOrgConfigurationSummary(str, Enum):
    """The configuration status."""

    ACTIVE = "ACTIVE"
    PROCESSING = "PROCESSING"
    FAILED = "FAILED"

    __str__ = str.__str__


StatusDetectionRuleOrgConfigurationSummaryOrStr: TypeAlias = Annotated[
    StatusDetectionRuleOrgConfigurationSummary | str, open_enum_validator(StatusDetectionRuleOrgConfigurationSummary)
]
