from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.status_dns_logs_configuration_result import StatusDnsLogsConfigurationResultOrStr


class DnsLogsConfigurationResult(SdkBaseModel):
    status: StatusDnsLogsConfigurationResultOrStr = Field(alias="Status")
    """Denotes whether DNS logs is enabled as a data source."""


class DnsLogsConfigurationResultDict(TypedDict):
    status: StatusDnsLogsConfigurationResultOrStr
