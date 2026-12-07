from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ManagementType(str, Enum):
    """Indicates how the GuardDuty security agent is managed for this resource. AUTO_MANAGED indicates that GuardDuty
    deploys and manages updates for this resource. MANUAL indicates that you are responsible to deploy, update, and
    manage the GuardDuty security agent updates for this resource. The DISABLED status doesn't apply to Amazon EC2
    instances and Amazon EKS clusters."""

    AUTO_MANAGED = "AUTO_MANAGED"
    MANUAL = "MANUAL"
    DISABLED = "DISABLED"

    __str__ = str.__str__


ManagementTypeOrStr: TypeAlias = Annotated[ManagementType | str, open_enum_validator(ManagementType)]
