from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.managed_by import ManagedByOrStr
from .enums.name_member_additional_configuration_result import NameMemberAdditionalConfigurationResultOrStr
from .enums.status_member_additional_configuration_result import StatusMemberAdditionalConfigurationResultOrStr


class MemberAdditionalConfigurationResult(SdkBaseModel):
    name: Optional[NameMemberAdditionalConfigurationResultOrStr] = Field(default=UNSET, alias="Name")
    """Indicates the name of the additional configuration that is set for the member account."""

    status: Optional[StatusMemberAdditionalConfigurationResultOrStr] = Field(default=UNSET, alias="Status")
    """Indicates the status of the additional configuration that is set for the member account."""

    updated_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="UpdatedAt")
    """The timestamp at which the additional configuration was set for the member account. This is in UTC format."""

    managed_by: Optional[ManagedByOrStr] = Field(default=UNSET, alias="ManagedBy")
    """Indicates what manages the additional configuration. A value of GUARDDUTY_POLICY means a GuardDuty policy manages
    the additional configuration."""


class MemberAdditionalConfigurationResultDict(TypedDict):
    name: NotRequired[NameMemberAdditionalConfigurationResultOrStr]
    status: NotRequired[StatusMemberAdditionalConfigurationResultOrStr]
    updated_at: NotRequired[RFC3339DateTime]
    managed_by: NotRequired[ManagedByOrStr]
