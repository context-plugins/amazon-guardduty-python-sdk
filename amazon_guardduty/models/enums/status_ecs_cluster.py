from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusEcsCluster(str, Enum):
    """The current status of the Amazon ECS cluster."""

    ACTIVE = "ACTIVE"
    PROVISIONING = "PROVISIONING"
    DEPROVISIONING = "DEPROVISIONING"
    FAILED = "FAILED"
    INACTIVE = "INACTIVE"

    __str__ = str.__str__


StatusEcsClusterOrStr: TypeAlias = Annotated[StatusEcsCluster | str, open_enum_validator(StatusEcsCluster)]
