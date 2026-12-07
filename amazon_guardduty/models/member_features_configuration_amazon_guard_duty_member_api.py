from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.name_member_features_configuration import NameMemberFeaturesConfigurationOrStr
from .enums.status_member_features_configuration import StatusMemberFeaturesConfigurationOrStr
from .member_additional_configuration_amazon_guard_duty_member_api import (
    MemberAdditionalConfigurationAmazonGuardDutyMemberApi,
    MemberAdditionalConfigurationAmazonGuardDutyMemberApiDict,
)


class MemberFeaturesConfigurationAmazonGuardDutyMemberApi(SdkBaseModel):
    name: Optional[NameMemberFeaturesConfigurationOrStr] = Field(default=UNSET, alias="Name")
    """The name of the feature."""

    status: Optional[StatusMemberFeaturesConfigurationOrStr] = Field(default=UNSET, alias="Status")
    """The status of the feature."""

    additional_configuration: Optional[list[MemberAdditionalConfigurationAmazonGuardDutyMemberApi]] = Field(
        default=UNSET, alias="AdditionalConfiguration"
    )
    """Additional configuration of the feature for the member account."""


class MemberFeaturesConfigurationAmazonGuardDutyMemberApiDict(TypedDict):
    name: NotRequired[NameMemberFeaturesConfigurationOrStr]
    status: NotRequired[StatusMemberFeaturesConfigurationOrStr]
    additional_configuration: NotRequired[list[MemberAdditionalConfigurationAmazonGuardDutyMemberApiDict]]
