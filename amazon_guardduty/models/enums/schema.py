from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Schema(str, Enum):
    """The schema version used by the rule definition."""

    CLOUD_TRAIL = "CloudTrail"

    __str__ = str.__str__


SchemaOrStr: TypeAlias = Annotated[Schema | str, open_enum_validator(Schema)]
