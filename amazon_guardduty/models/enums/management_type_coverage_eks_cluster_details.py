from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ManagementTypeCoverageEksClusterDetails(str, Enum):
    """Indicates how the Amazon EKS add-on GuardDuty agent is managed for this EKS cluster. AUTO_MANAGED indicates
    GuardDuty deploys and manages updates for this resource. MANUAL indicates that you are responsible to deploy,
    update, and manage the Amazon EKS add-on GuardDuty agent for this resource."""

    AUTO_MANAGED = "AUTO_MANAGED"
    MANUAL = "MANUAL"
    DISABLED = "DISABLED"

    __str__ = str.__str__


ManagementTypeCoverageEksClusterDetailsOrStr: TypeAlias = Annotated[
    ManagementTypeCoverageEksClusterDetails | str, open_enum_validator(ManagementTypeCoverageEksClusterDetails)
]
