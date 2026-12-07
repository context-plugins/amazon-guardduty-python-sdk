from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .data_source_free_trial import DataSourceFreeTrial, DataSourceFreeTrialDict
from .kubernetes_data_source_free_trial import KubernetesDataSourceFreeTrial, KubernetesDataSourceFreeTrialDict
from .malware_protection_data_source_free_trial import (
    MalwareProtectionDataSourceFreeTrial,
    MalwareProtectionDataSourceFreeTrialDict,
)


class DataSourcesFreeTrial(SdkBaseModel):
    cloud_trail: Optional[DataSourceFreeTrial] = Field(default=UNSET, alias="CloudTrail")
    dns_logs: Optional[DataSourceFreeTrial] = Field(default=UNSET, alias="DnsLogs")
    flow_logs: Optional[DataSourceFreeTrial] = Field(default=UNSET, alias="FlowLogs")
    s3_logs: Optional[DataSourceFreeTrial] = Field(default=UNSET, alias="S3Logs")
    kubernetes: Optional[KubernetesDataSourceFreeTrial] = Field(default=UNSET, alias="Kubernetes")
    malware_protection: Optional[MalwareProtectionDataSourceFreeTrial] = Field(default=UNSET, alias="MalwareProtection")


class DataSourcesFreeTrialDict(TypedDict):
    cloud_trail: NotRequired[DataSourceFreeTrialDict]
    dns_logs: NotRequired[DataSourceFreeTrialDict]
    flow_logs: NotRequired[DataSourceFreeTrialDict]
    s3_logs: NotRequired[DataSourceFreeTrialDict]
    kubernetes: NotRequired[KubernetesDataSourceFreeTrialDict]
    malware_protection: NotRequired[MalwareProtectionDataSourceFreeTrialDict]
