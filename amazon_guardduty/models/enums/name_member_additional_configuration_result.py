from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class NameMemberAdditionalConfigurationResult(str, Enum):
    """Indicates the name of the additional configuration that is set for the member account."""

    EKS_ADDON_MANAGEMENT = "EKS_ADDON_MANAGEMENT"
    ECS_FARGATE_AGENT_MANAGEMENT = "ECS_FARGATE_AGENT_MANAGEMENT"
    EC2_AGENT_MANAGEMENT = "EC2_AGENT_MANAGEMENT"
    RDS_DATA_RISK = "RDS_DATA_RISK"

    __str__ = str.__str__


NameMemberAdditionalConfigurationResultOrStr: TypeAlias = Annotated[
    NameMemberAdditionalConfigurationResult | str, open_enum_validator(NameMemberAdditionalConfigurationResult)
]
