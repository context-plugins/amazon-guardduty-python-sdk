from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AutoEnableOrganizationAdditionalConfiguration(str, Enum):
    """The status of the additional configuration that will be configured for the organization. Use one of the following
    values to configure the feature status for the entire organization: NEW: Indicates that when a new account joins the
    organization, they will have the additional configuration enabled automatically. ALL: Indicates that all accounts in
    the organization have the additional configuration enabled automatically. This includes NEW accounts that join the
    organization and accounts that may have been suspended or removed from the organization in GuardDuty. It may take up
    to 24 hours to updat"""

    NEW = "NEW"
    NONE = "NONE"
    ALL = "ALL"

    __str__ = str.__str__


AutoEnableOrganizationAdditionalConfigurationOrStr: TypeAlias = Annotated[
    AutoEnableOrganizationAdditionalConfiguration | str,
    open_enum_validator(AutoEnableOrganizationAdditionalConfiguration),
]
