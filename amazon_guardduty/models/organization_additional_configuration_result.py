from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.auto_enable_organization_additional_configuration_result import (
    AutoEnableOrganizationAdditionalConfigurationResultOrStr,
)
from .enums.name_organization_additional_configuration_result import NameOrganizationAdditionalConfigurationResultOrStr


class OrganizationAdditionalConfigurationResult(SdkBaseModel):
    name: Optional[NameOrganizationAdditionalConfigurationResultOrStr] = Field(default=UNSET, alias="Name")
    """The name of the additional configuration that is configured for the member accounts within the organization.
    These values are applicable to only Runtime Monitoring protection plan."""

    auto_enable: Optional[AutoEnableOrganizationAdditionalConfigurationResultOrStr] = Field(
        default=UNSET, alias="AutoEnable"
    )
    """Describes the status of the additional configuration that is configured for the member accounts within the
    organization. One of the following values is the status for the entire organization: NEW: Indicates that when a new
    account joins the organization, they will have the additional configuration enabled automatically. ALL: Indicates
    that all accounts in the organization have the additional configuration enabled automatically. This includes NEW
    accounts that join the organization and accounts that may have been suspended or removed from the organization in
    GuardDuty. It may take up to 24 hour"""


class OrganizationAdditionalConfigurationResultDict(TypedDict):
    name: NotRequired[NameOrganizationAdditionalConfigurationResultOrStr]
    auto_enable: NotRequired[AutoEnableOrganizationAdditionalConfigurationResultOrStr]
