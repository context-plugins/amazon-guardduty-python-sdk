from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .incremental_scan_details import IncrementalScanDetails, IncrementalScanDetailsDict
from .scan_configuration_recovery_point import ScanConfigurationRecoveryPoint, ScanConfigurationRecoveryPointDict
from .trigger_details import TriggerDetails, TriggerDetailsDict


class ScanConfiguration(SdkBaseModel):
    role: Optional[str] = Field(default=UNSET, alias="Role")
    """Amazon Resource Name (ARN) of the IAM role that should contain the required permissions for the scan."""

    trigger_details: Optional[TriggerDetails] = Field(default=UNSET, alias="TriggerDetails")
    incremental_scan_details: Optional[IncrementalScanDetails] = Field(default=UNSET, alias="IncrementalScanDetails")
    recovery_point: Optional[ScanConfigurationRecoveryPoint] = Field(default=UNSET, alias="RecoveryPoint")


class ScanConfigurationDict(TypedDict):
    role: NotRequired[str]
    trigger_details: NotRequired[TriggerDetailsDict]
    incremental_scan_details: NotRequired[IncrementalScanDetailsDict]
    recovery_point: NotRequired[ScanConfigurationRecoveryPointDict]
