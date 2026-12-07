from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .continuous_scan_details import ContinuousScanDetails, ContinuousScanDetailsDict


class RecoveryPoint(SdkBaseModel):
    backup_vault_name: str = Field(alias="BackupVaultName")
    """The name of the Amazon Web Services Backup vault that contains the name of the recovery point to be scanned."""

    continuous_scan_details: Optional[ContinuousScanDetails] = Field(default=UNSET, alias="ContinuousScanDetails")


class RecoveryPointDict(TypedDict):
    backup_vault_name: str
    continuous_scan_details: NotRequired[ContinuousScanDetailsDict]
