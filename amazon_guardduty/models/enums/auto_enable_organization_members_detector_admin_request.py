from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AutoEnableOrganizationMembersDetectorAdminRequest(str, Enum):
    """Indicates the auto-enablement configuration of GuardDuty for the member accounts in the organization. You must
    provide a value for either autoEnableOrganizationMembers or autoEnable. Use one of the following configuration
    values for autoEnableOrganizationMembers: NEW: Indicates that when a new account joins the organization, they will
    have GuardDuty enabled automatically. ALL: Indicates that all accounts in the organization have GuardDuty enabled
    automatically. This includes NEW accounts that join the organization and accounts that may have been suspended or
    removed from the organization in Gu"""

    NEW = "NEW"
    ALL = "ALL"
    NONE = "NONE"

    __str__ = str.__str__


AutoEnableOrganizationMembersDetectorAdminRequestOrStr: TypeAlias = Annotated[
    AutoEnableOrganizationMembersDetectorAdminRequest | str,
    open_enum_validator(AutoEnableOrganizationMembersDetectorAdminRequest),
]
