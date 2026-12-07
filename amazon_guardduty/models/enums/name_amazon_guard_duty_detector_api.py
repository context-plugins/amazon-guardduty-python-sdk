from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class NameAmazonGuardDutyDetectorApi(str, Enum):
    """The name of the feature for which the free trial is configured."""

    FLOW_LOGS = "FLOW_LOGS"
    CLOUD_TRAIL = "CLOUD_TRAIL"
    DNS_LOGS = "DNS_LOGS"
    S3_DATA_EVENTS = "S3_DATA_EVENTS"
    EKS_AUDIT_LOGS = "EKS_AUDIT_LOGS"
    EBS_MALWARE_PROTECTION = "EBS_MALWARE_PROTECTION"
    RDS_LOGIN_EVENTS = "RDS_LOGIN_EVENTS"
    LAMBDA_NETWORK_LOGS = "LAMBDA_NETWORK_LOGS"
    EKS_RUNTIME_MONITORING = "EKS_RUNTIME_MONITORING"
    EC2_RUNTIME_MONITORING = "EC2_RUNTIME_MONITORING"
    FARGATE_RUNTIME_MONITORING = "FARGATE_RUNTIME_MONITORING"
    AI_PROTECTION = "AI_PROTECTION"

    __str__ = str.__str__


NameAmazonGuardDutyDetectorApiOrStr: TypeAlias = Annotated[
    NameAmazonGuardDutyDetectorApi | str, open_enum_validator(NameAmazonGuardDutyDetectorApi)
]
