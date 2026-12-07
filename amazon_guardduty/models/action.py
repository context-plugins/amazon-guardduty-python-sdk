from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .aws_api_call_action import AwsApiCallAction, AwsApiCallActionDict
from .dns_request_action import DnsRequestAction, DnsRequestActionDict
from .kubernetes_api_call_action import KubernetesApiCallAction, KubernetesApiCallActionDict
from .kubernetes_permission_checked_details import (
    KubernetesPermissionCheckedDetails,
    KubernetesPermissionCheckedDetailsDict,
)
from .kubernetes_role_binding_details import KubernetesRoleBindingDetails, KubernetesRoleBindingDetailsDict
from .kubernetes_role_details import KubernetesRoleDetails, KubernetesRoleDetailsDict
from .network_connection_action import NetworkConnectionAction, NetworkConnectionActionDict
from .port_probe_action import PortProbeAction, PortProbeActionDict
from .rds_login_attempt_action import RdsLoginAttemptAction, RdsLoginAttemptActionDict


class Action(SdkBaseModel):
    action_type: Optional[str] = Field(default=UNSET, alias="ActionType")
    """The GuardDuty finding activity type."""

    aws_api_call_action: Optional[AwsApiCallAction] = Field(default=UNSET, alias="AwsApiCallAction")
    dns_request_action: Optional[DnsRequestAction] = Field(default=UNSET, alias="DnsRequestAction")
    network_connection_action: Optional[NetworkConnectionAction] = Field(default=UNSET, alias="NetworkConnectionAction")
    port_probe_action: Optional[PortProbeAction] = Field(default=UNSET, alias="PortProbeAction")
    kubernetes_api_call_action: Optional[KubernetesApiCallAction] = Field(
        default=UNSET, alias="KubernetesApiCallAction"
    )
    kubernetes_permission_checked_details: Optional[KubernetesPermissionCheckedDetails] = Field(
        default=UNSET, alias="KubernetesPermissionCheckedDetails"
    )
    kubernetes_role_binding_details: Optional[KubernetesRoleBindingDetails] = Field(
        default=UNSET, alias="KubernetesRoleBindingDetails"
    )
    kubernetes_role_details: Optional[KubernetesRoleDetails] = Field(default=UNSET, alias="KubernetesRoleDetails")
    rds_login_attempt_action: Optional[RdsLoginAttemptAction] = Field(default=UNSET, alias="RdsLoginAttemptAction")


class ActionDict(TypedDict):
    action_type: NotRequired[str]
    aws_api_call_action: NotRequired[AwsApiCallActionDict]
    dns_request_action: NotRequired[DnsRequestActionDict]
    network_connection_action: NotRequired[NetworkConnectionActionDict]
    port_probe_action: NotRequired[PortProbeActionDict]
    kubernetes_api_call_action: NotRequired[KubernetesApiCallActionDict]
    kubernetes_permission_checked_details: NotRequired[KubernetesPermissionCheckedDetailsDict]
    kubernetes_role_binding_details: NotRequired[KubernetesRoleBindingDetailsDict]
    kubernetes_role_details: NotRequired[KubernetesRoleDetailsDict]
    rds_login_attempt_action: NotRequired[RdsLoginAttemptActionDict]
