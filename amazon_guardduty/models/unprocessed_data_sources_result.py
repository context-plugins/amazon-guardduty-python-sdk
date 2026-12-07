from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .malware_protection_configuration_result import (
    MalwareProtectionConfigurationResult,
    MalwareProtectionConfigurationResultDict,
)


class UnprocessedDataSourcesResult(SdkBaseModel):
    malware_protection: Optional[MalwareProtectionConfigurationResult] = Field(default=UNSET, alias="MalwareProtection")


class UnprocessedDataSourcesResultDict(TypedDict):
    malware_protection: NotRequired[MalwareProtectionConfigurationResultDict]
