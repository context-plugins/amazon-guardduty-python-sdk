from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AutoEnable(str, Enum):
    """Describes the status of the feature that is configured for the member accounts within the organization. NEW:
    Indicates that when a new account joins the organization, they will have the feature enabled automatically. ALL:
    Indicates that all accounts in the organization have the feature enabled automatically. This includes NEW accounts
    that join the organization and accounts that may have been suspended or removed from the organization in GuardDuty.
    NONE: Indicates that the feature will not be automatically enabled for any account in the organization. In this
    case, each account will be managed"""

    NEW = "NEW"
    NONE = "NONE"
    ALL = "ALL"

    __str__ = str.__str__


AutoEnableOrStr: TypeAlias = Annotated[AutoEnable | str, open_enum_validator(AutoEnable)]
