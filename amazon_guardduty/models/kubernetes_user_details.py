from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .impersonated_user import ImpersonatedUser, ImpersonatedUserDict


class KubernetesUserDetails(SdkBaseModel):
    username: Optional[str] = Field(default=UNSET, alias="Username")
    """The username of the user who called the Kubernetes API."""

    uid: Optional[str] = Field(default=UNSET, alias="Uid")
    """The user ID of the user who called the Kubernetes API."""

    groups: Optional[list[str]] = Field(default=UNSET, alias="Groups")
    """The groups that include the user who called the Kubernetes API."""

    session_name: Optional[list[str]] = Field(default=UNSET, alias="SessionName")
    """Entity that assumes the IAM role when Kubernetes RBAC permissions are assigned to that role."""

    impersonated_user: Optional[ImpersonatedUser] = Field(default=UNSET, alias="ImpersonatedUser")


class KubernetesUserDetailsDict(TypedDict):
    username: NotRequired[str]
    uid: NotRequired[str]
    groups: NotRequired[list[str]]
    session_name: NotRequired[list[str]]
    impersonated_user: NotRequired[ImpersonatedUserDict]
