from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.status_flow_logs_configuration_result import StatusFlowLogsConfigurationResultOrStr


class FlowLogsConfigurationResult(SdkBaseModel):
    status: StatusFlowLogsConfigurationResultOrStr = Field(alias="Status")
    """Denotes whether VPC flow logs is enabled as a data source."""


class FlowLogsConfigurationResultDict(TypedDict):
    status: StatusFlowLogsConfigurationResultOrStr
