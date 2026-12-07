from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class KubernetesPermissionCheckedDetails(SdkBaseModel):
    verb: Optional[str] = Field(default=UNSET, alias="Verb")
    """The verb component of the Kubernetes API call. For example, when you check whether or not you have the permission
    to call the CreatePod API, the verb component will be Create."""

    resource: Optional[str] = Field(default=UNSET, alias="Resource")
    """The Kubernetes resource with which your Kubernetes API call will interact."""

    namespace: Optional[str] = Field(default=UNSET, alias="Namespace")
    """The namespace where the Kubernetes API action will take place."""

    allowed: Optional[bool] = Field(default=UNSET, alias="Allowed")
    """Information whether the user has the permission to call the Kubernetes API."""


class KubernetesPermissionCheckedDetailsDict(TypedDict):
    verb: NotRequired[str]
    resource: NotRequired[str]
    namespace: NotRequired[str]
    allowed: NotRequired[bool]
