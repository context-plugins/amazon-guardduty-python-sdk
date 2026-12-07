from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ApiCall(SdkBaseModel):
    operation: Optional[str] = Field(default=UNSET, alias="Operation")
    """The name of the API operation that was invoked."""

    service: Optional[str] = Field(default=UNSET, alias="Service")
    """The service that the API operation was invoked against."""

    error: Optional[str] = Field(default=UNSET, alias="Error")
    """The error code that was returned, if the API call failed."""

    user_agent: Optional[str] = Field(default=UNSET, alias="UserAgent")
    """User agent in the request to the API operation"""


class ApiCallDict(TypedDict):
    operation: NotRequired[str]
    service: NotRequired[str]
    error: NotRequired[str]
    user_agent: NotRequired[str]
