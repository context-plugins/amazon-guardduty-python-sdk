from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Owner(SdkBaseModel):
    id: Optional[str] = Field(default=UNSET, alias="Id")
    """The canonical user ID of the bucket owner. For information about locating your canonical user ID see Finding Your
    Account Canonical User ID."""


class OwnerDict(TypedDict):
    id: NotRequired[str]
