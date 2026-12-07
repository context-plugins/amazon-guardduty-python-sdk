from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class FormatDetectorThreatintelsetRequest(str, Enum):
    """The format of the file that contains the ThreatIntelSet."""

    TXT = "TXT"
    STIX = "STIX"
    OTX_CSV = "OTX_CSV"
    ALIEN_VAULT = "ALIEN_VAULT"
    PROOF_POINT = "PROOF_POINT"
    FIRE_EYE = "FIRE_EYE"

    __str__ = str.__str__


FormatDetectorThreatintelsetRequestOrStr: TypeAlias = Annotated[
    FormatDetectorThreatintelsetRequest | str, open_enum_validator(FormatDetectorThreatintelsetRequest)
]
