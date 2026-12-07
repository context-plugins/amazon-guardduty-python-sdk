from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class EbsSnapshotPreservation(str, Enum):
    """An enum value representing possible snapshot preservation settings."""

    NO_RETENTION = "NO_RETENTION"
    RETENTION_WITH_FINDING = "RETENTION_WITH_FINDING"

    __str__ = str.__str__


EbsSnapshotPreservationOrStr: TypeAlias = Annotated[
    EbsSnapshotPreservation | str, open_enum_validator(EbsSnapshotPreservation)
]
