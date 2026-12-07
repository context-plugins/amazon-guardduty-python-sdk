from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AutoEnableOrganizationMembers(str, Enum):
    """Indicates the auto-enablement configuration of GuardDuty or any of the corresponding protection plans for the
    member accounts in the organization. NEW: Indicates that when a new account joins the organization, they will have
    GuardDuty or any of the corresponding protection plans enabled automatically. ALL: Indicates that all accounts in
    the organization have GuardDuty and any of the corresponding protection plans enabled automatically. This includes
    NEW accounts that join the organization and accounts that may have been suspended or removed from the organization
    in GuardDuty. NONE: Indicates t"""

    NEW = "NEW"
    ALL = "ALL"
    NONE = "NONE"

    __str__ = str.__str__


AutoEnableOrganizationMembersOrStr: TypeAlias = Annotated[
    AutoEnableOrganizationMembers | str, open_enum_validator(AutoEnableOrganizationMembers)
]
