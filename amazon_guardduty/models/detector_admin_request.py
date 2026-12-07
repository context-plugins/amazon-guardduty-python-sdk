from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.auto_enable_organization_members_detector_admin_request import (
    AutoEnableOrganizationMembersDetectorAdminRequestOrStr,
)
from .organization_data_source_configurations import (
    OrganizationDataSourceConfigurations,
    OrganizationDataSourceConfigurationsDict,
)
from .organization_feature_configuration import OrganizationFeatureConfiguration, OrganizationFeatureConfigurationDict


class DetectorAdminRequest(SdkBaseModel):
    auto_enable: Optional[bool] = Field(default=UNSET, alias="AutoEnable")
    """Represents whether to automatically enable member accounts in the organization. This applies to only new member
    accounts, not the existing member accounts. When a new account joins the organization, the chosen features will be
    enabled for them by default. Even though this is still supported, we recommend using AutoEnableOrganizationMembers
    to achieve the similar results. You must provide a value for either autoEnableOrganizationMembers or autoEnable."""

    data_sources: Optional[OrganizationDataSourceConfigurations] = Field(default=UNSET, alias="DataSources")
    features: Optional[list[OrganizationFeatureConfiguration]] = Field(default=UNSET, alias="Features")
    """A list of features that will be configured for the organization."""

    auto_enable_organization_members: Optional[AutoEnableOrganizationMembersDetectorAdminRequestOrStr] = Field(
        default=UNSET, alias="AutoEnableOrganizationMembers"
    )
    """Indicates the auto-enablement configuration of GuardDuty for the member accounts in the organization. You must
    provide a value for either autoEnableOrganizationMembers or autoEnable. Use one of the following configuration
    values for autoEnableOrganizationMembers: NEW: Indicates that when a new account joins the organization, they will
    have GuardDuty enabled automatically. ALL: Indicates that all accounts in the organization have GuardDuty enabled
    automatically. This includes NEW accounts that join the organization and accounts that may have been suspended or
    removed from the organization in Gu"""


class DetectorAdminRequestDict(TypedDict):
    auto_enable: NotRequired[bool]
    data_sources: NotRequired[OrganizationDataSourceConfigurationsDict]
    features: NotRequired[list[OrganizationFeatureConfigurationDict]]
    auto_enable_organization_members: NotRequired[AutoEnableOrganizationMembersDetectorAdminRequestOrStr]
