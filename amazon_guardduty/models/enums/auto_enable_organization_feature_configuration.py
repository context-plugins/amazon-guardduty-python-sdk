from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AutoEnableOrganizationFeatureConfiguration(str, Enum):
    """Describes the status of the feature that is configured for the member accounts within the organization. One of
    the following values is the status for the entire organization: NEW: Indicates that when a new account joins the
    organization, they will have the feature enabled automatically. ALL: Indicates that all accounts in the organization
    have the feature enabled automatically. This includes NEW accounts that join the organization and accounts that may
    have been suspended or removed from the organization in GuardDuty. It may take up to 24 hours to update the
    configuration for all the member ac"""

    NEW = "NEW"
    NONE = "NONE"
    ALL = "ALL"

    __str__ = str.__str__


AutoEnableOrganizationFeatureConfigurationOrStr: TypeAlias = Annotated[
    AutoEnableOrganizationFeatureConfiguration | str, open_enum_validator(AutoEnableOrganizationFeatureConfiguration)
]
