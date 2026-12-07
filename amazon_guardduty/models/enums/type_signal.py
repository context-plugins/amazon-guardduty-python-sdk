from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeSignal(str, Enum):
    """The type of the signal used to identify an attack sequence. Signals can be GuardDuty findings or activities
    observed in data sources that GuardDuty monitors. For more information, see Foundational data sources in the Amazon
    GuardDuty User Guide. A signal type can be one of the valid values listed in this API. Here are the related
    descriptions: FINDING - Individually generated GuardDuty finding. CLOUD_TRAIL - Activity observed from CloudTrail
    logs S3_DATA_EVENTS - Activity observed from CloudTrail data events for S3. Activities associated with this type
    will show up only when you have enabled G"""

    FINDING = "FINDING"
    CLOUD_TRAIL = "CLOUD_TRAIL"
    S3_DATA_EVENTS = "S3_DATA_EVENTS"
    EKS_AUDIT_LOGS = "EKS_AUDIT_LOGS"
    FLOW_LOGS = "FLOW_LOGS"
    DNS_LOGS = "DNS_LOGS"
    RUNTIME_MONITORING = "RUNTIME_MONITORING"

    __str__ = str.__str__


TypeSignalOrStr: TypeAlias = Annotated[TypeSignal | str, open_enum_validator(TypeSignal)]
