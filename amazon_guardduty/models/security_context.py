from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class SecurityContext(SdkBaseModel):
    privileged: Optional[bool] = Field(default=UNSET, alias="Privileged")
    """Whether the container is privileged."""

    allow_privilege_escalation: Optional[bool] = Field(default=UNSET, alias="AllowPrivilegeEscalation")
    """Whether or not a container or a Kubernetes pod is allowed to gain more privileges than its parent process."""


class SecurityContextDict(TypedDict):
    privileged: NotRequired[bool]
    allow_privilege_escalation: NotRequired[bool]
