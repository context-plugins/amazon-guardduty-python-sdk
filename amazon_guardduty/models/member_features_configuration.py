from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.name_member_features_configuration import NameMemberFeaturesConfigurationOrStr
from .enums.status_variant_ovrfnh import StatusVariantOvrfnhOrStr
from .member_additional_configuration import MemberAdditionalConfiguration, MemberAdditionalConfigurationDict


class MemberFeaturesConfiguration(SdkBaseModel):
    name: Optional[NameMemberFeaturesConfigurationOrStr] = Field(default=UNSET, alias="Name")
    """The name of the feature."""

    status: Optional[StatusVariantOvrfnhOrStr] = Field(default=UNSET, alias="Status")
    """The status of the feature."""

    additional_configuration: Optional[list[MemberAdditionalConfiguration]] = Field(
        default=UNSET, alias="AdditionalConfiguration"
    )
    """Additional configuration of the feature for the member account."""


class MemberFeaturesConfigurationDict(TypedDict):
    name: NotRequired[NameMemberFeaturesConfigurationOrStr]
    status: NotRequired[StatusVariantOvrfnhOrStr]
    additional_configuration: NotRequired[list[MemberAdditionalConfigurationDict]]
