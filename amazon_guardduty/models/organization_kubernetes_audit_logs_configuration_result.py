from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class OrganizationKubernetesAuditLogsConfigurationResult(SdkBaseModel):
    auto_enable: bool = Field(alias="AutoEnable")
    """Whether Kubernetes audit logs data source should be auto-enabled for new members joining the organization."""


class OrganizationKubernetesAuditLogsConfigurationResultDict(TypedDict):
    auto_enable: bool
