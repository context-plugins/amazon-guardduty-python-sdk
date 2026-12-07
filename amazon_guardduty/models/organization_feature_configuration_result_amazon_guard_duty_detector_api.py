from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.auto_enable import AutoEnableOrStr
from .enums.name_organization_feature_configuration_result import NameOrganizationFeatureConfigurationResultOrStr
from .organization_additional_configuration_result import (
    OrganizationAdditionalConfigurationResult,
    OrganizationAdditionalConfigurationResultDict,
)


class OrganizationFeatureConfigurationResultAmazonGuardDutyDetectorApi(SdkBaseModel):
    name: Optional[NameOrganizationFeatureConfigurationResultOrStr] = Field(default=UNSET, alias="Name")
    """The name of the feature that is configured for the member accounts within the organization."""

    auto_enable: Optional[AutoEnableOrStr] = Field(default=UNSET, alias="AutoEnable")
    """Describes the status of the feature that is configured for the member accounts within the organization. NEW:
    Indicates that when a new account joins the organization, they will have the feature enabled automatically. ALL:
    Indicates that all accounts in the organization have the feature enabled automatically. This includes NEW accounts
    that join the organization and accounts that may have been suspended or removed from the organization in GuardDuty.
    NONE: Indicates that the feature will not be automatically enabled for any account in the organization. In this
    case, each account will be managed"""

    additional_configuration: Optional[list[OrganizationAdditionalConfigurationResult]] = Field(
        default=UNSET, alias="AdditionalConfiguration"
    )
    """The additional configuration that is configured for the member accounts within the organization."""


class OrganizationFeatureConfigurationResultAmazonGuardDutyDetectorApiDict(TypedDict):
    name: NotRequired[NameOrganizationFeatureConfigurationResultOrStr]
    auto_enable: NotRequired[AutoEnableOrStr]
    additional_configuration: NotRequired[list[OrganizationAdditionalConfigurationResultDict]]
