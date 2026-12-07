from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusKubernetesAuditLogsConfigurationResult(str, Enum):
    """A value that describes whether Kubernetes audit logs are enabled as a data source."""

    ENABLED = "ENABLED"
    DISABLED = "DISABLED"

    __str__ = str.__str__


StatusKubernetesAuditLogsConfigurationResultOrStr: TypeAlias = Annotated[
    StatusKubernetesAuditLogsConfigurationResult | str,
    open_enum_validator(StatusKubernetesAuditLogsConfigurationResult),
]
