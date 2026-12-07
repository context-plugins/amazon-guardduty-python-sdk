from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.name_member_additional_configuration import NameMemberAdditionalConfigurationOrStr
from .enums.status_member_additional_configuration import StatusMemberAdditionalConfigurationOrStr


class MemberAdditionalConfigurationAmazonGuardDutyMemberApi(SdkBaseModel):
    name: Optional[NameMemberAdditionalConfigurationOrStr] = Field(default=UNSET, alias="Name")
    """Name of the additional configuration."""

    status: Optional[StatusMemberAdditionalConfigurationOrStr] = Field(default=UNSET, alias="Status")
    """Status of the additional configuration."""


class MemberAdditionalConfigurationAmazonGuardDutyMemberApiDict(TypedDict):
    name: NotRequired[NameMemberAdditionalConfigurationOrStr]
    status: NotRequired[StatusMemberAdditionalConfigurationOrStr]
