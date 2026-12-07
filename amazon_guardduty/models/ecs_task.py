from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.launch_type import LaunchTypeOrStr


class EcsTask(SdkBaseModel):
    created_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreatedAt")
    """The timestamp indicating when the Amazon ECS task was created, in UTC format."""

    task_definition_arn: Optional[str] = Field(default=UNSET, alias="TaskDefinitionArn")
    """The ARN of task definition which describes the container and volume definitions of the Amazon ECS task."""

    launch_type: Optional[LaunchTypeOrStr] = Field(default=UNSET, alias="LaunchType")
    """The infrastructure type on which the Amazon ECS task runs."""

    container_uids: Optional[list[str]] = Field(default=UNSET, alias="ContainerUids")
    """A list of unique identifiers for the containers associated with the Amazon ECS task."""


class EcsTaskDict(TypedDict):
    created_at: NotRequired[RFC3339DateTime]
    task_definition_arn: NotRequired[str]
    launch_type: NotRequired[LaunchTypeOrStr]
    container_uids: NotRequired[list[str]]
