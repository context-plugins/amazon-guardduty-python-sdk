from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DomainDetails(SdkBaseModel):
    domain: Optional[str] = Field(default=UNSET, alias="Domain")
    """The domain information for the Amazon Web Services API call."""


class DomainDetailsDict(TypedDict):
    domain: NotRequired[str]
