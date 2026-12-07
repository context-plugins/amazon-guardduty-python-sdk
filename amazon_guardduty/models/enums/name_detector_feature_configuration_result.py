from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class NameDetectorFeatureConfigurationResult(str, Enum):
    """Indicates the name of the feature that can be enabled for the detector."""

    FLOW_LOGS = "FLOW_LOGS"
    CLOUD_TRAIL = "CLOUD_TRAIL"
    DNS_LOGS = "DNS_LOGS"
    S3_DATA_EVENTS = "S3_DATA_EVENTS"
    EKS_AUDIT_LOGS = "EKS_AUDIT_LOGS"
    EBS_MALWARE_PROTECTION = "EBS_MALWARE_PROTECTION"
    RDS_LOGIN_EVENTS = "RDS_LOGIN_EVENTS"
    LAMBDA_NETWORK_LOGS = "LAMBDA_NETWORK_LOGS"
    EKS_RUNTIME_MONITORING = "EKS_RUNTIME_MONITORING"
    RUNTIME_MONITORING = "RUNTIME_MONITORING"
    AI_PROTECTION = "AI_PROTECTION"
    AI_ANALYST = "AI_ANALYST"

    __str__ = str.__str__


NameDetectorFeatureConfigurationResultOrStr: TypeAlias = Annotated[
    NameDetectorFeatureConfigurationResult | str, open_enum_validator(NameDetectorFeatureConfigurationResult)
]
