from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class CriterionKeyFilterCriterion(str, Enum):
    """An enum value representing possible scan properties to match with given scan entries."""

    EC2_INSTANCE_ARN = "EC2_INSTANCE_ARN"
    SCAN_ID = "SCAN_ID"
    ACCOUNT_ID = "ACCOUNT_ID"
    GUARDDUTY_FINDING_ID = "GUARDDUTY_FINDING_ID"
    SCAN_START_TIME = "SCAN_START_TIME"
    SCAN_STATUS = "SCAN_STATUS"
    SCAN_TYPE = "SCAN_TYPE"

    __str__ = str.__str__


CriterionKeyFilterCriterionOrStr: TypeAlias = Annotated[
    CriterionKeyFilterCriterion | str, open_enum_validator(CriterionKeyFilterCriterion)
]
