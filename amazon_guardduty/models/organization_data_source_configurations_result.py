from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .organization_kubernetes_configuration_result import (
    OrganizationKubernetesConfigurationResult,
    OrganizationKubernetesConfigurationResultDict,
)
from .organization_malware_protection_configuration_result import (
    OrganizationMalwareProtectionConfigurationResult,
    OrganizationMalwareProtectionConfigurationResultDict,
)
from .organization_s3_logs_configuration_result import (
    OrganizationS3LogsConfigurationResult,
    OrganizationS3LogsConfigurationResultDict,
)


class OrganizationDataSourceConfigurationsResult(SdkBaseModel):
    s3_logs: OrganizationS3LogsConfigurationResult = Field(alias="S3Logs")
    kubernetes: Optional[OrganizationKubernetesConfigurationResult] = Field(default=UNSET, alias="Kubernetes")
    malware_protection: Optional[OrganizationMalwareProtectionConfigurationResult] = Field(
        default=UNSET, alias="MalwareProtection"
    )


class OrganizationDataSourceConfigurationsResultDict(TypedDict):
    s3_logs: OrganizationS3LogsConfigurationResultDict
    kubernetes: NotRequired[OrganizationKubernetesConfigurationResultDict]
    malware_protection: NotRequired[OrganizationMalwareProtectionConfigurationResultDict]
