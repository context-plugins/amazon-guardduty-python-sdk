from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class MfaStatus(str, Enum):
    """Indicates whether or not multi-factor authencation (MFA) was used during authentication. In Amazon Web Services
    CloudTrail, you can find this value as userIdentity.sessionContext.attributes.mfaAuthenticated."""

    ENABLED = "ENABLED"
    DISABLED = "DISABLED"

    __str__ = str.__str__


MfaStatusOrStr: TypeAlias = Annotated[MfaStatus | str, open_enum_validator(MfaStatus)]
