from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AttributeName(str, Enum):
    """Represents the field name used to sort the coverage details. Replace the enum value CLUSTER_NAME with
    EKS_CLUSTER_NAME. CLUSTER_NAME has been deprecated."""

    ACCOUNT_ID = "ACCOUNT_ID"
    COVERAGE_STATUS = "COVERAGE_STATUS"
    ISSUE = "ISSUE"
    ADDON_VERSION = "ADDON_VERSION"
    UPDATED_AT = "UPDATED_AT"
    CLUSTER_NAME = "CLUSTER_NAME"
    EKS_CLUSTER_NAME = "EKS_CLUSTER_NAME"
    ECS_CLUSTER_NAME = "ECS_CLUSTER_NAME"
    INSTANCE_ID = "INSTANCE_ID"

    __str__ = str.__str__


AttributeNameOrStr: TypeAlias = Annotated[AttributeName | str, open_enum_validator(AttributeName)]
