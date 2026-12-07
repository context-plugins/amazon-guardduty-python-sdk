from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusEksCluster(str, Enum):
    """The current status of the Amazon EKS cluster."""

    CREATING = "CREATING"
    ACTIVE = "ACTIVE"
    DELETING = "DELETING"
    FAILED = "FAILED"
    UPDATING = "UPDATING"
    PENDING = "PENDING"

    __str__ = str.__str__


StatusEksClusterOrStr: TypeAlias = Annotated[StatusEksCluster | str, open_enum_validator(StatusEksCluster)]
