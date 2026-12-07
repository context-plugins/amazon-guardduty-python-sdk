from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class NameOrganizationFeatureConfiguration(str, Enum):
    """The name of the feature that will be configured for the organization."""

    S3_DATA_EVENTS = "S3_DATA_EVENTS"
    EKS_AUDIT_LOGS = "EKS_AUDIT_LOGS"
    EBS_MALWARE_PROTECTION = "EBS_MALWARE_PROTECTION"
    RDS_LOGIN_EVENTS = "RDS_LOGIN_EVENTS"
    LAMBDA_NETWORK_LOGS = "LAMBDA_NETWORK_LOGS"
    EKS_RUNTIME_MONITORING = "EKS_RUNTIME_MONITORING"
    RUNTIME_MONITORING = "RUNTIME_MONITORING"
    AI_PROTECTION = "AI_PROTECTION"

    __str__ = str.__str__


NameOrganizationFeatureConfigurationOrStr: TypeAlias = Annotated[
    NameOrganizationFeatureConfiguration | str, open_enum_validator(NameOrganizationFeatureConfiguration)
]
