from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .organization_kubernetes_configuration import (
    OrganizationKubernetesConfiguration,
    OrganizationKubernetesConfigurationDict,
)
from .organization_malware_protection_configuration import (
    OrganizationMalwareProtectionConfiguration,
    OrganizationMalwareProtectionConfigurationDict,
)
from .organization_s3_logs_configuration import OrganizationS3LogsConfiguration, OrganizationS3LogsConfigurationDict


class OrganizationDataSourceConfigurations(SdkBaseModel):
    s3_logs: Optional[OrganizationS3LogsConfiguration] = Field(default=UNSET, alias="S3Logs")
    kubernetes: Optional[OrganizationKubernetesConfiguration] = Field(default=UNSET, alias="Kubernetes")
    malware_protection: Optional[OrganizationMalwareProtectionConfiguration] = Field(
        default=UNSET, alias="MalwareProtection"
    )


class OrganizationDataSourceConfigurationsDict(TypedDict):
    s3_logs: NotRequired[OrganizationS3LogsConfigurationDict]
    kubernetes: NotRequired[OrganizationKubernetesConfigurationDict]
    malware_protection: NotRequired[OrganizationMalwareProtectionConfigurationDict]
