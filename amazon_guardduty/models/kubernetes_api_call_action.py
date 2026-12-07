from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .remote_ip_details import RemoteIpDetails, RemoteIpDetailsDict


class KubernetesApiCallAction(SdkBaseModel):
    request_uri: Optional[str] = Field(default=UNSET, alias="RequestUri")
    """The Kubernetes API request URI."""

    verb: Optional[str] = Field(default=UNSET, alias="Verb")
    """The Kubernetes API request HTTP verb."""

    resource: Optional[str] = Field(default=UNSET, alias="Resource")
    """The resource component in the Kubernetes API call action."""

    subresource: Optional[str] = Field(default=UNSET, alias="Subresource")
    """The name of the sub-resource in the Kubernetes API call action."""

    namespace: Optional[str] = Field(default=UNSET, alias="Namespace")
    """The name of the namespace where the Kubernetes API call action takes place."""

    resource_name: Optional[str] = Field(default=UNSET, alias="ResourceName")
    """The name of the resource in the Kubernetes API call action."""

    source_ips: Optional[list[str]] = Field(default=UNSET, alias="SourceIps")
    """The IP of the Kubernetes API caller and the IPs of any proxies or load balancers between the caller and the API
    endpoint."""

    user_agent: Optional[str] = Field(default=UNSET, alias="UserAgent")
    """The user agent of the caller of the Kubernetes API."""

    remote_ip_details: Optional[RemoteIpDetails] = Field(default=UNSET, alias="RemoteIpDetails")
    status_code: Optional[int] = Field(default=UNSET, alias="StatusCode")
    """The resulting HTTP response code of the Kubernetes API call action."""

    parameters: Optional[str] = Field(default=UNSET, alias="Parameters")
    """Parameters related to the Kubernetes API call action."""


class KubernetesApiCallActionDict(TypedDict):
    request_uri: NotRequired[str]
    verb: NotRequired[str]
    resource: NotRequired[str]
    subresource: NotRequired[str]
    namespace: NotRequired[str]
    resource_name: NotRequired[str]
    source_ips: NotRequired[list[str]]
    user_agent: NotRequired[str]
    remote_ip_details: NotRequired[RemoteIpDetailsDict]
    status_code: NotRequired[int]
    parameters: NotRequired[str]
