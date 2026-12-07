from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ModeDetectionRuleOrgConfigurationSummary(str, Enum):
    """The rule execution mode."""

    LIVE = "LIVE"
    DRY_RUN = "DRY_RUN"

    __str__ = str.__str__


ModeDetectionRuleOrgConfigurationSummaryOrStr: TypeAlias = Annotated[
    ModeDetectionRuleOrgConfigurationSummary | str, open_enum_validator(ModeDetectionRuleOrgConfigurationSummary)
]
