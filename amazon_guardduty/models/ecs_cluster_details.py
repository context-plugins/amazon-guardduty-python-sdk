from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .ecs_task_details import EcsTaskDetails, EcsTaskDetailsDict
from .tag_model import TagModel, TagModelDict


class EcsClusterDetails(SdkBaseModel):
    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The name of the ECS Cluster."""

    arn: Optional[str] = Field(default=UNSET, alias="Arn")
    """The Amazon Resource Name (ARN) that identifies the cluster."""

    status: Optional[str] = Field(default=UNSET, alias="Status")
    """The status of the ECS cluster."""

    active_services_count: Optional[int] = Field(default=UNSET, alias="ActiveServicesCount")
    """The number of services that are running on the cluster in an ACTIVE state."""

    registered_container_instances_count: Optional[int] = Field(
        default=UNSET, alias="RegisteredContainerInstancesCount"
    )
    """The number of container instances registered into the cluster."""

    running_tasks_count: Optional[int] = Field(default=UNSET, alias="RunningTasksCount")
    """The number of tasks in the cluster that are in the RUNNING state."""

    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """The tags of the ECS Cluster."""

    task_details: Optional[EcsTaskDetails] = Field(default=UNSET, alias="TaskDetails")


class EcsClusterDetailsDict(TypedDict):
    name: NotRequired[str]
    arn: NotRequired[str]
    status: NotRequired[str]
    active_services_count: NotRequired[int]
    registered_container_instances_count: NotRequired[int]
    running_tasks_count: NotRequired[int]
    tags: NotRequired[list[TagModelDict]]
    task_details: NotRequired[EcsTaskDetailsDict]
