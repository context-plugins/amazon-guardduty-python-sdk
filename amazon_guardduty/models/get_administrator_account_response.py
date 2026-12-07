from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .administrator import Administrator, AdministratorDict


class GetAdministratorAccountResponse(SdkBaseModel):
    administrator: Administrator = Field(alias="Administrator")


class GetAdministratorAccountResponseDict(TypedDict):
    administrator: AdministratorDict
