from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .scan_configuration_continuous_scan_details import (
    ScanConfigurationContinuousScanDetails,
    ScanConfigurationContinuousScanDetailsDict,
)


class RecoveryPointDetails(SdkBaseModel):
    recovery_point_arn: Optional[str] = Field(default=UNSET, alias="RecoveryPointArn")
    """The Amazon Resource Name (ARN) of the recovery point."""

    backup_vault_name: Optional[str] = Field(default=UNSET, alias="BackupVaultName")
    """The name of the backup vault containing the recovery point."""

    continuous_scan_details: Optional[ScanConfigurationContinuousScanDetails] = Field(
        default=UNSET, alias="ContinuousScanDetails"
    )


class RecoveryPointDetailsDict(TypedDict):
    recovery_point_arn: NotRequired[str]
    backup_vault_name: NotRequired[str]
    continuous_scan_details: NotRequired[ScanConfigurationContinuousScanDetailsDict]
