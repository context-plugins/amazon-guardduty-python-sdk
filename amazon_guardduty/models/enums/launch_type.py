from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class LaunchType(str, Enum):
    """The infrastructure type on which the Amazon ECS task runs."""

    FARGATE = "FARGATE"
    EC2 = "EC2"

    __str__ = str.__str__


LaunchTypeOrStr: TypeAlias = Annotated[LaunchType | str, open_enum_validator(LaunchType)]
