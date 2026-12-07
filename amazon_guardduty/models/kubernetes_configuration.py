from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .kubernetes_audit_logs_configuration import KubernetesAuditLogsConfiguration, KubernetesAuditLogsConfigurationDict


class KubernetesConfiguration(SdkBaseModel):
    audit_logs: KubernetesAuditLogsConfiguration = Field(alias="AuditLogs")


class KubernetesConfigurationDict(TypedDict):
    audit_logs: KubernetesAuditLogsConfigurationDict
