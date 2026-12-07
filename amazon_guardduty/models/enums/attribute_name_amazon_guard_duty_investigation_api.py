from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AttributeNameAmazonGuardDutyInvestigationApi(str, Enum):
    """The attribute by which to sort investigations."""

    START_TIME = "START_TIME"
    END_TIME = "END_TIME"
    STATUS = "STATUS"
    RISK_LEVEL = "RISK_LEVEL"
    CONFIDENCE = "CONFIDENCE"

    __str__ = str.__str__


AttributeNameAmazonGuardDutyInvestigationApiOrStr: TypeAlias = Annotated[
    AttributeNameAmazonGuardDutyInvestigationApi | str,
    open_enum_validator(AttributeNameAmazonGuardDutyInvestigationApi),
]
