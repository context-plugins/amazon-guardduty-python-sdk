from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .domain_details import DomainDetails, DomainDetailsDict
from .remote_account_details import RemoteAccountDetails, RemoteAccountDetailsDict
from .remote_ip_details import RemoteIpDetails, RemoteIpDetailsDict


class AwsApiCallAction(SdkBaseModel):
    api: Optional[str] = Field(default=UNSET, alias="Api")
    """The Amazon Web Services API name."""

    caller_type: Optional[str] = Field(default=UNSET, alias="CallerType")
    """The Amazon Web Services API caller type."""

    domain_details: Optional[DomainDetails] = Field(default=UNSET, alias="DomainDetails")
    error_code: Optional[str] = Field(default=UNSET, alias="ErrorCode")
    """The error code of the failed Amazon Web Services API action."""

    user_agent: Optional[str] = Field(default=UNSET, alias="UserAgent")
    """The agent through which the API request was made."""

    remote_ip_details: Optional[RemoteIpDetails] = Field(default=UNSET, alias="RemoteIpDetails")
    service_name: Optional[str] = Field(default=UNSET, alias="ServiceName")
    """The Amazon Web Services service name whose API was invoked."""

    remote_account_details: Optional[RemoteAccountDetails] = Field(default=UNSET, alias="RemoteAccountDetails")
    affected_resources: Optional[dict[str, str]] = Field(default=UNSET, alias="AffectedResources")
    """The details of the Amazon Web Services account that made the API call. This field identifies the resources that
    were affected by this API call."""


class AwsApiCallActionDict(TypedDict):
    api: NotRequired[str]
    caller_type: NotRequired[str]
    domain_details: NotRequired[DomainDetailsDict]
    error_code: NotRequired[str]
    user_agent: NotRequired[str]
    remote_ip_details: NotRequired[RemoteIpDetailsDict]
    service_name: NotRequired[str]
    remote_account_details: NotRequired[RemoteAccountDetailsDict]
    affected_resources: NotRequired[dict[str, str]]
