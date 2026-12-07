from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .kubernetes_configuration import KubernetesConfiguration, KubernetesConfigurationDict
from .malware_protection_configuration import MalwareProtectionConfiguration, MalwareProtectionConfigurationDict
from .s3_logs_configuration import S3LogsConfiguration, S3LogsConfigurationDict


class DataSourceConfigurations(SdkBaseModel):
    s3_logs: Optional[S3LogsConfiguration] = Field(default=UNSET, alias="S3Logs")
    kubernetes: Optional[KubernetesConfiguration] = Field(default=UNSET, alias="Kubernetes")
    malware_protection: Optional[MalwareProtectionConfiguration] = Field(default=UNSET, alias="MalwareProtection")


class DataSourceConfigurationsDict(TypedDict):
    s3_logs: NotRequired[S3LogsConfigurationDict]
    kubernetes: NotRequired[KubernetesConfigurationDict]
    malware_protection: NotRequired[MalwareProtectionConfigurationDict]
