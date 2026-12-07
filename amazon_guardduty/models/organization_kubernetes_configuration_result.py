from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .organization_kubernetes_audit_logs_configuration_result import (
    OrganizationKubernetesAuditLogsConfigurationResult,
    OrganizationKubernetesAuditLogsConfigurationResultDict,
)


class OrganizationKubernetesConfigurationResult(SdkBaseModel):
    audit_logs: OrganizationKubernetesAuditLogsConfigurationResult = Field(alias="AuditLogs")


class OrganizationKubernetesConfigurationResultDict(TypedDict):
    audit_logs: OrganizationKubernetesAuditLogsConfigurationResultDict
