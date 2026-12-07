from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.auto_enable_organization_additional_configuration import AutoEnableOrganizationAdditionalConfigurationOrStr
from .enums.name_organization_additional_configuration import NameOrganizationAdditionalConfigurationOrStr


class OrganizationAdditionalConfiguration(SdkBaseModel):
    name: Optional[NameOrganizationAdditionalConfigurationOrStr] = Field(default=UNSET, alias="Name")
    """The name of the additional configuration that will be configured for the organization. These values are
    applicable to only Runtime Monitoring protection plan."""

    auto_enable: Optional[AutoEnableOrganizationAdditionalConfigurationOrStr] = Field(default=UNSET, alias="AutoEnable")
    """The status of the additional configuration that will be configured for the organization. Use one of the following
    values to configure the feature status for the entire organization: NEW: Indicates that when a new account joins the
    organization, they will have the additional configuration enabled automatically. ALL: Indicates that all accounts in
    the organization have the additional configuration enabled automatically. This includes NEW accounts that join the
    organization and accounts that may have been suspended or removed from the organization in GuardDuty. It may take up
    to 24 hours to updat"""


class OrganizationAdditionalConfigurationDict(TypedDict):
    name: NotRequired[NameOrganizationAdditionalConfigurationOrStr]
    auto_enable: NotRequired[AutoEnableOrganizationAdditionalConfigurationOrStr]
