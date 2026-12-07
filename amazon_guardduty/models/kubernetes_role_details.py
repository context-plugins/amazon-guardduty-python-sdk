from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class KubernetesRoleDetails(SdkBaseModel):
    kind: Optional[str] = Field(default=UNSET, alias="Kind")
    """The kind of role. For this API, the value of kind will be Role."""

    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The name of the Kubernetes role."""

    uid: Optional[str] = Field(default=UNSET, alias="Uid")
    """The unique identifier of the Kubernetes role name."""


class KubernetesRoleDetailsDict(TypedDict):
    kind: NotRequired[str]
    name: NotRequired[str]
    uid: NotRequired[str]
