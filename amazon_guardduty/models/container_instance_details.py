from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ContainerInstanceDetails(SdkBaseModel):
    covered_container_instances: Optional[int] = Field(default=UNSET, alias="CoveredContainerInstances")
    """Represents the nodes in the Amazon ECS cluster that has a HEALTHY coverage status."""

    compatible_container_instances: Optional[int] = Field(default=UNSET, alias="CompatibleContainerInstances")
    """Represents total number of nodes in the Amazon ECS cluster."""


class ContainerInstanceDetailsDict(TypedDict):
    covered_container_instances: NotRequired[int]
    compatible_container_instances: NotRequired[int]
