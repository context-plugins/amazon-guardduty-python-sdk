from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.managed_by_member_features_configuration_result import ManagedByMemberFeaturesConfigurationResultOrStr
from .enums.name_member_features_configuration_result import NameMemberFeaturesConfigurationResultOrStr
from .enums.status_member_features_configuration_result import StatusMemberFeaturesConfigurationResultOrStr
from .member_additional_configuration_result import (
    MemberAdditionalConfigurationResult,
    MemberAdditionalConfigurationResultDict,
)


class MemberFeaturesConfigurationResultAmazonGuardDutyMemberApi(SdkBaseModel):
    name: Optional[NameMemberFeaturesConfigurationResultOrStr] = Field(default=UNSET, alias="Name")
    """Indicates the name of the feature that is enabled for the detector."""

    status: Optional[StatusMemberFeaturesConfigurationResultOrStr] = Field(default=UNSET, alias="Status")
    """Indicates the status of the feature that is enabled for the detector."""

    updated_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="UpdatedAt")
    """The timestamp at which the feature object was updated."""

    additional_configuration: Optional[list[MemberAdditionalConfigurationResult]] = Field(
        default=UNSET, alias="AdditionalConfiguration"
    )
    """Indicates the additional configuration of the feature that is configured for the member account."""

    managed_by: Optional[ManagedByMemberFeaturesConfigurationResultOrStr] = Field(default=UNSET, alias="ManagedBy")
    """Indicates what manages the feature. A value of GUARDDUTY_POLICY means a GuardDuty policy manages the feature."""


class MemberFeaturesConfigurationResultAmazonGuardDutyMemberApiDict(TypedDict):
    name: NotRequired[NameMemberFeaturesConfigurationResultOrStr]
    status: NotRequired[StatusMemberFeaturesConfigurationResultOrStr]
    updated_at: NotRequired[RFC3339DateTime]
    additional_configuration: NotRequired[list[MemberAdditionalConfigurationResultDict]]
    managed_by: NotRequired[ManagedByMemberFeaturesConfigurationResultOrStr]
