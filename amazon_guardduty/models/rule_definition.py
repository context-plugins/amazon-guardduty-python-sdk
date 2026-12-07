from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class RuleDefinition(SdkBaseModel):
    expression: str = Field(alias="Expression")
    """The detection logic expression for the rule."""


class RuleDefinitionDict(TypedDict):
    expression: str
