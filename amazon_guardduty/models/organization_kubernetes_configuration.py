from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .organization_kubernetes_audit_logs_configuration import (
    OrganizationKubernetesAuditLogsConfiguration,
    OrganizationKubernetesAuditLogsConfigurationDict,
)


class OrganizationKubernetesConfiguration(SdkBaseModel):
    audit_logs: OrganizationKubernetesAuditLogsConfiguration = Field(alias="AuditLogs")


class OrganizationKubernetesConfigurationDict(TypedDict):
    audit_logs: OrganizationKubernetesAuditLogsConfigurationDict
