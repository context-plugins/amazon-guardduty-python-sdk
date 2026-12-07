from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .container import Container, ContainerDict
from .tag_model import TagModel, TagModelDict
from .volume import Volume, VolumeDict


class EcsTaskDetails(SdkBaseModel):
    arn: Optional[str] = Field(default=UNSET, alias="Arn")
    """The Amazon Resource Name (ARN) of the task."""

    definition_arn: Optional[str] = Field(default=UNSET, alias="DefinitionArn")
    """The ARN of the task definition that creates the task."""

    version: Optional[str] = Field(default=UNSET, alias="Version")
    """The version counter for the task."""

    task_created_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="TaskCreatedAt")
    """The Unix timestamp for the time when the task was created."""

    started_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="StartedAt")
    """The Unix timestamp for the time when the task started."""

    started_by: Optional[str] = Field(default=UNSET, alias="StartedBy")
    """Contains the tag specified when a task is started."""

    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """The tags of the ECS Task."""

    volumes: Optional[list[Volume]] = Field(default=UNSET, alias="Volumes")
    """The list of data volume definitions for the task."""

    containers: Optional[list[Container]] = Field(default=UNSET, alias="Containers")
    """The containers that's associated with the task."""

    group: Optional[str] = Field(default=UNSET, alias="Group")
    """The name of the task group that's associated with the task."""

    launch_type: Optional[str] = Field(default=UNSET, alias="LaunchType")
    """A capacity on which the task is running. For example, Fargate and EC2."""


class EcsTaskDetailsDict(TypedDict):
    arn: NotRequired[str]
    definition_arn: NotRequired[str]
    version: NotRequired[str]
    task_created_at: NotRequired[RFC3339DateTime]
    started_at: NotRequired[RFC3339DateTime]
    started_by: NotRequired[str]
    tags: NotRequired[list[TagModelDict]]
    volumes: NotRequired[list[VolumeDict]]
    containers: NotRequired[list[ContainerDict]]
    group: NotRequired[str]
    launch_type: NotRequired[str]
