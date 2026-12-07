from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Feedback(str, Enum):
    """The feedback for the finding."""

    USEFUL = "USEFUL"
    NOT_USEFUL = "NOT_USEFUL"

    __str__ = str.__str__


FeedbackOrStr: TypeAlias = Annotated[Feedback | str, open_enum_validator(Feedback)]
