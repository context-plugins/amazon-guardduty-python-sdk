from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class NameMemberAdditionalConfiguration(str, Enum):
    """Name of the additional configuration."""

    EKS_ADDON_MANAGEMENT = "EKS_ADDON_MANAGEMENT"
    ECS_FARGATE_AGENT_MANAGEMENT = "ECS_FARGATE_AGENT_MANAGEMENT"
    EC2_AGENT_MANAGEMENT = "EC2_AGENT_MANAGEMENT"
    RDS_DATA_RISK = "RDS_DATA_RISK"

    __str__ = str.__str__


NameMemberAdditionalConfigurationOrStr: TypeAlias = Annotated[
    NameMemberAdditionalConfiguration | str, open_enum_validator(NameMemberAdditionalConfiguration)
]
