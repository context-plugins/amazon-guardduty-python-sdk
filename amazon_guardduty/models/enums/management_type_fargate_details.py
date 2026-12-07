from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ManagementTypeFargateDetails(str, Enum):
    """Indicates how the GuardDuty security agent is managed for this resource. AUTO_MANAGED indicates that GuardDuty
    deploys and manages updates for this resource. DISABLED indicates that the deployment of the GuardDuty security
    agent is disabled for this resource. The MANUAL status doesn't apply to the Amazon Web Services Fargate (Amazon ECS
    only) woprkloads."""

    AUTO_MANAGED = "AUTO_MANAGED"
    MANUAL = "MANUAL"
    DISABLED = "DISABLED"

    __str__ = str.__str__


ManagementTypeFargateDetailsOrStr: TypeAlias = Annotated[
    ManagementTypeFargateDetails | str, open_enum_validator(ManagementTypeFargateDetails)
]
