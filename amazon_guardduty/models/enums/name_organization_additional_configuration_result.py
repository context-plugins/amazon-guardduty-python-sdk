from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class NameOrganizationAdditionalConfigurationResult(str, Enum):
    """The name of the additional configuration that is configured for the member accounts within the organization.
    These values are applicable to only Runtime Monitoring protection plan."""

    EKS_ADDON_MANAGEMENT = "EKS_ADDON_MANAGEMENT"
    ECS_FARGATE_AGENT_MANAGEMENT = "ECS_FARGATE_AGENT_MANAGEMENT"
    EC2_AGENT_MANAGEMENT = "EC2_AGENT_MANAGEMENT"
    RDS_DATA_RISK = "RDS_DATA_RISK"

    __str__ = str.__str__


NameOrganizationAdditionalConfigurationResultOrStr: TypeAlias = Annotated[
    NameOrganizationAdditionalConfigurationResult | str,
    open_enum_validator(NameOrganizationAdditionalConfigurationResult),
]
