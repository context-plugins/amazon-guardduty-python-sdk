from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusAmazonGuardDutyInvestigationApi(str, Enum):
    """The current status of the investigation. Possible values are RUNNING, COMPLETED, and FAILED."""

    RUNNING = "RUNNING"
    COMPLETED = "COMPLETED"
    FAILED = "FAILED"

    __str__ = str.__str__


StatusAmazonGuardDutyInvestigationApiOrStr: TypeAlias = Annotated[
    StatusAmazonGuardDutyInvestigationApi | str, open_enum_validator(StatusAmazonGuardDutyInvestigationApi)
]
