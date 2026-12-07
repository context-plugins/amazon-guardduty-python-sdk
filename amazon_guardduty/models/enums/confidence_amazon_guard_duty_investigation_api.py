from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ConfidenceAmazonGuardDutyInvestigationApi(str, Enum):
    """The confidence level of the investigation's assessment. Possible values are Unknown, Low, Medium, and High."""

    UNKNOWN = "Unknown"
    LOW = "Low"
    MEDIUM = "Medium"
    HIGH = "High"

    __str__ = str.__str__


ConfidenceAmazonGuardDutyInvestigationApiOrStr: TypeAlias = Annotated[
    ConfidenceAmazonGuardDutyInvestigationApi | str, open_enum_validator(ConfidenceAmazonGuardDutyInvestigationApi)
]
