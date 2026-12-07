from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .login_attribute import LoginAttribute, LoginAttributeDict
from .remote_ip_details import RemoteIpDetails, RemoteIpDetailsDict


class RdsLoginAttemptAction(SdkBaseModel):
    remote_ip_details: Optional[RemoteIpDetails] = Field(default=UNSET, alias="RemoteIpDetails")
    login_attributes: Optional[list[LoginAttribute]] = Field(default=UNSET, alias="LoginAttributes")
    """Indicates the login attributes used in the login attempt."""


class RdsLoginAttemptActionDict(TypedDict):
    remote_ip_details: NotRequired[RemoteIpDetailsDict]
    login_attributes: NotRequired[list[LoginAttributeDict]]
