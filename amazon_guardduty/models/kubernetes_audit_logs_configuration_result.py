from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.status_kubernetes_audit_logs_configuration_result import StatusKubernetesAuditLogsConfigurationResultOrStr


class KubernetesAuditLogsConfigurationResult(SdkBaseModel):
    status: StatusKubernetesAuditLogsConfigurationResultOrStr = Field(alias="Status")
    """A value that describes whether Kubernetes audit logs are enabled as a data source."""


class KubernetesAuditLogsConfigurationResultDict(TypedDict):
    status: StatusKubernetesAuditLogsConfigurationResultOrStr
