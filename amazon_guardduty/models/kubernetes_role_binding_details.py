from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class KubernetesRoleBindingDetails(SdkBaseModel):
    kind: Optional[str] = Field(default=UNSET, alias="Kind")
    """The kind of the role. For role binding, this value will be RoleBinding."""

    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The name of the RoleBinding."""

    uid: Optional[str] = Field(default=UNSET, alias="Uid")
    """The unique identifier of the role binding."""

    role_ref_name: Optional[str] = Field(default=UNSET, alias="RoleRefName")
    """The name of the role being referenced. This must match the name of the Role or ClusterRole that you want to bind
    to."""

    role_ref_kind: Optional[str] = Field(default=UNSET, alias="RoleRefKind")
    """The type of the role being referenced. This could be either Role or ClusterRole."""


class KubernetesRoleBindingDetailsDict(TypedDict):
    kind: NotRequired[str]
    name: NotRequired[str]
    uid: NotRequired[str]
    role_ref_name: NotRequired[str]
    role_ref_kind: NotRequired[str]
