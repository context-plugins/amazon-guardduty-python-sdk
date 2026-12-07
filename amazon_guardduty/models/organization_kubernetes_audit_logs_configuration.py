from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class OrganizationKubernetesAuditLogsConfiguration(SdkBaseModel):
    auto_enable: bool = Field(alias="AutoEnable")
    """A value that contains information on whether Kubernetes audit logs should be enabled automatically as a data
    source for the organization."""


class OrganizationKubernetesAuditLogsConfigurationDict(TypedDict):
    auto_enable: bool
