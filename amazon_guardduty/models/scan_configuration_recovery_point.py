from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .scan_configuration_continuous_scan_details import (
    ScanConfigurationContinuousScanDetails,
    ScanConfigurationContinuousScanDetailsDict,
)


class ScanConfigurationRecoveryPoint(SdkBaseModel):
    backup_vault_name: Optional[str] = Field(default=UNSET, alias="BackupVaultName")
    """The name of the Amazon Web Services Backup vault that contains the recovery point for the scanned."""

    continuous_scan_details: Optional[ScanConfigurationContinuousScanDetails] = Field(
        default=UNSET, alias="ContinuousScanDetails"
    )


class ScanConfigurationRecoveryPointDict(TypedDict):
    backup_vault_name: NotRequired[str]
    continuous_scan_details: NotRequired[ScanConfigurationContinuousScanDetailsDict]
