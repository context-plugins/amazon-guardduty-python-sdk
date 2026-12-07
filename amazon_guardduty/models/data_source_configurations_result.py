from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .cloud_trail_configuration_result import CloudTrailConfigurationResult, CloudTrailConfigurationResultDict
from .dns_logs_configuration_result import DnsLogsConfigurationResult, DnsLogsConfigurationResultDict
from .flow_logs_configuration_result import FlowLogsConfigurationResult, FlowLogsConfigurationResultDict
from .kubernetes_configuration_result import KubernetesConfigurationResult, KubernetesConfigurationResultDict
from .malware_protection_configuration_result import (
    MalwareProtectionConfigurationResult,
    MalwareProtectionConfigurationResultDict,
)
from .s3_logs_configuration_result import S3LogsConfigurationResult, S3LogsConfigurationResultDict


class DataSourceConfigurationsResult(SdkBaseModel):
    cloud_trail: CloudTrailConfigurationResult = Field(alias="CloudTrail")
    dns_logs: DnsLogsConfigurationResult = Field(alias="DNSLogs")
    flow_logs: FlowLogsConfigurationResult = Field(alias="FlowLogs")
    s3_logs: S3LogsConfigurationResult = Field(alias="S3Logs")
    kubernetes: Optional[KubernetesConfigurationResult] = Field(default=UNSET, alias="Kubernetes")
    malware_protection: Optional[MalwareProtectionConfigurationResult] = Field(default=UNSET, alias="MalwareProtection")


class DataSourceConfigurationsResultDict(TypedDict):
    cloud_trail: CloudTrailConfigurationResultDict
    dns_logs: DnsLogsConfigurationResultDict
    flow_logs: FlowLogsConfigurationResultDict
    s3_logs: S3LogsConfigurationResultDict
    kubernetes: NotRequired[KubernetesConfigurationResultDict]
    malware_protection: NotRequired[MalwareProtectionConfigurationResultDict]
