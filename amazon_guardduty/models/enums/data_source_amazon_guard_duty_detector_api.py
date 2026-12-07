from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class DataSourceAmazonGuardDutyDetectorApi(str, Enum):
    """The data source type that generated usage."""

    FLOW_LOGS = "FLOW_LOGS"
    CLOUD_TRAIL = "CLOUD_TRAIL"
    DNS_LOGS = "DNS_LOGS"
    S3_LOGS = "S3_LOGS"
    KUBERNETES_AUDIT_LOGS = "KUBERNETES_AUDIT_LOGS"
    EC2_MALWARE_SCAN = "EC2_MALWARE_SCAN"

    __str__ = str.__str__


DataSourceAmazonGuardDutyDetectorApiOrStr: TypeAlias = Annotated[
    DataSourceAmazonGuardDutyDetectorApi | str, open_enum_validator(DataSourceAmazonGuardDutyDetectorApi)
]
