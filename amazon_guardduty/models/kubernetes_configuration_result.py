from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .kubernetes_audit_logs_configuration_result import (
    KubernetesAuditLogsConfigurationResult,
    KubernetesAuditLogsConfigurationResultDict,
)


class KubernetesConfigurationResult(SdkBaseModel):
    audit_logs: KubernetesAuditLogsConfigurationResult = Field(alias="AuditLogs")


class KubernetesConfigurationResultDict(TypedDict):
    audit_logs: KubernetesAuditLogsConfigurationResultDict
