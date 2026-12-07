from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .master import Master, MasterDict


class GetMasterAccountResponse(SdkBaseModel):
    master: Master = Field(alias="Master")


class GetMasterAccountResponseDict(TypedDict):
    master: MasterDict
