from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class KubernetesAuditLogsConfiguration(SdkBaseModel):
    enable: bool = Field(alias="Enable")
    """The status of Kubernetes audit logs as a data source."""


class KubernetesAuditLogsConfigurationDict(TypedDict):
    enable: bool
