from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.auto_enable_organization_feature_configuration import AutoEnableOrganizationFeatureConfigurationOrStr
from .enums.name_organization_feature_configuration import NameOrganizationFeatureConfigurationOrStr
from .organization_additional_configuration import (
    OrganizationAdditionalConfiguration,
    OrganizationAdditionalConfigurationDict,
)


class OrganizationFeatureConfiguration(SdkBaseModel):
    name: Optional[NameOrganizationFeatureConfigurationOrStr] = Field(default=UNSET, alias="Name")
    """The name of the feature that will be configured for the organization."""

    auto_enable: Optional[AutoEnableOrganizationFeatureConfigurationOrStr] = Field(default=UNSET, alias="AutoEnable")
    """Describes the status of the feature that is configured for the member accounts within the organization. One of
    the following values is the status for the entire organization: NEW: Indicates that when a new account joins the
    organization, they will have the feature enabled automatically. ALL: Indicates that all accounts in the organization
    have the feature enabled automatically. This includes NEW accounts that join the organization and accounts that may
    have been suspended or removed from the organization in GuardDuty. It may take up to 24 hours to update the
    configuration for all the member ac"""

    additional_configuration: Optional[list[OrganizationAdditionalConfiguration]] = Field(
        default=UNSET, alias="AdditionalConfiguration"
    )
    """The additional information that will be configured for the organization."""


class OrganizationFeatureConfigurationDict(TypedDict):
    name: NotRequired[NameOrganizationFeatureConfigurationOrStr]
    auto_enable: NotRequired[AutoEnableOrganizationFeatureConfigurationOrStr]
    additional_configuration: NotRequired[list[OrganizationAdditionalConfigurationDict]]
