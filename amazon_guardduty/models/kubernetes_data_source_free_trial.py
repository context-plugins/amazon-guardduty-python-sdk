from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .data_source_free_trial import DataSourceFreeTrial, DataSourceFreeTrialDict


class KubernetesDataSourceFreeTrial(SdkBaseModel):
    audit_logs: Optional[DataSourceFreeTrial] = Field(default=UNSET, alias="AuditLogs")


class KubernetesDataSourceFreeTrialDict(TypedDict):
    audit_logs: NotRequired[DataSourceFreeTrialDict]
