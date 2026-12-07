from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class CoverageStatus(str, Enum):
    """Represents the status of the EKS cluster coverage."""

    HEALTHY = "HEALTHY"
    UNHEALTHY = "UNHEALTHY"

    __str__ = str.__str__


CoverageStatusOrStr: TypeAlias = Annotated[CoverageStatus | str, open_enum_validator(CoverageStatus)]
