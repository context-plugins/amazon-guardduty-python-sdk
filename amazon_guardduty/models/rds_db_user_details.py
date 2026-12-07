from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class RdsDbUserDetails(SdkBaseModel):
    user: Optional[str] = Field(default=UNSET, alias="User")
    """The user name used in the anomalous login attempt."""

    application: Optional[str] = Field(default=UNSET, alias="Application")
    """The application name used in the anomalous login attempt."""

    database: Optional[str] = Field(default=UNSET, alias="Database")
    """The name of the database instance involved in the anomalous login attempt."""

    ssl: Optional[str] = Field(default=UNSET, alias="Ssl")
    """The version of the Secure Socket Layer (SSL) used for the network."""

    auth_method: Optional[str] = Field(default=UNSET, alias="AuthMethod")
    """The authentication method used by the user involved in the finding."""


class RdsDbUserDetailsDict(TypedDict):
    user: NotRequired[str]
    application: NotRequired[str]
    database: NotRequired[str]
    ssl: NotRequired[str]
    auth_method: NotRequired[str]
