from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.auto_enable_organization_members import AutoEnableOrganizationMembersOrStr
from .organization_data_source_configurations_result import (
    OrganizationDataSourceConfigurationsResult,
    OrganizationDataSourceConfigurationsResultDict,
)
from .organization_feature_configuration_result import (
    OrganizationFeatureConfigurationResult,
    OrganizationFeatureConfigurationResultDict,
)


class DescribeOrganizationConfigurationResponse(SdkBaseModel):
    auto_enable: Optional[bool] = Field(default=UNSET, alias="AutoEnable")
    """Indicates whether GuardDuty is automatically enabled for accounts added to the organization. Even though this is
    still supported, we recommend using AutoEnableOrganizationMembers to achieve the similar results."""

    member_account_limit_reached: bool = Field(alias="MemberAccountLimitReached")
    """Indicates whether the maximum number of allowed member accounts are already associated with the delegated
    administrator account for your organization."""

    data_sources: Optional[OrganizationDataSourceConfigurationsResult] = Field(default=UNSET, alias="DataSources")
    features: Optional[list[OrganizationFeatureConfigurationResult]] = Field(default=UNSET, alias="Features")
    """A list of features that are configured for this organization."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The pagination parameter to be used on the next list operation to retrieve more items."""

    auto_enable_organization_members: Optional[AutoEnableOrganizationMembersOrStr] = Field(
        default=UNSET, alias="AutoEnableOrganizationMembers"
    )
    """Indicates the auto-enablement configuration of GuardDuty or any of the corresponding protection plans for the
    member accounts in the organization. NEW: Indicates that when a new account joins the organization, they will have
    GuardDuty or any of the corresponding protection plans enabled automatically. ALL: Indicates that all accounts in
    the organization have GuardDuty and any of the corresponding protection plans enabled automatically. This includes
    NEW accounts that join the organization and accounts that may have been suspended or removed from the organization
    in GuardDuty. NONE: Indicates t"""


class DescribeOrganizationConfigurationResponseDict(TypedDict):
    auto_enable: NotRequired[bool]
    member_account_limit_reached: bool
    data_sources: NotRequired[OrganizationDataSourceConfigurationsResultDict]
    features: NotRequired[list[OrganizationFeatureConfigurationResultDict]]
    next_token: NotRequired[str]
    auto_enable_organization_members: NotRequired[AutoEnableOrganizationMembersOrStr]
