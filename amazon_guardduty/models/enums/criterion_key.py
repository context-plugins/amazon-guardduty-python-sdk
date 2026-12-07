from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class CriterionKey(str, Enum):
    """An enum value representing possible filter fields. Replace the enum value CLUSTER_NAME with EKS_CLUSTER_NAME.
    CLUSTER_NAME has been deprecated."""

    ACCOUNT_ID = "ACCOUNT_ID"
    RESOURCE_TYPE = "RESOURCE_TYPE"
    COVERAGE_STATUS = "COVERAGE_STATUS"
    ADDON_VERSION = "ADDON_VERSION"
    CLUSTER_NAME = "CLUSTER_NAME"
    ECS_CLUSTER_NAME = "ECS_CLUSTER_NAME"
    MANAGEMENT_TYPE = "MANAGEMENT_TYPE"
    EKS_CLUSTER_NAME = "EKS_CLUSTER_NAME"
    AGENT_VERSION = "AGENT_VERSION"
    INSTANCE_ID = "INSTANCE_ID"
    CLUSTER_ARN = "CLUSTER_ARN"

    __str__ = str.__str__


CriterionKeyOrStr: TypeAlias = Annotated[CriterionKey | str, open_enum_validator(CriterionKey)]
