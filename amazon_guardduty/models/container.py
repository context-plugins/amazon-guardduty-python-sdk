from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .security_context import SecurityContext, SecurityContextDict
from .volume_mount import VolumeMount, VolumeMountDict


class Container(SdkBaseModel):
    container_runtime: Optional[str] = Field(default=UNSET, alias="ContainerRuntime")
    """The container runtime (such as, Docker or containerd) used to run the container."""

    id: Optional[str] = Field(default=UNSET, alias="Id")
    """Container ID."""

    name: Optional[str] = Field(default=UNSET, alias="Name")
    """Container name."""

    image: Optional[str] = Field(default=UNSET, alias="Image")
    """Container image."""

    image_prefix: Optional[str] = Field(default=UNSET, alias="ImagePrefix")
    """Part of the image name before the last slash. For example, imagePrefix for
    public.ecr.aws/amazonlinux/amazonlinux:latest would be public.ecr.aws/amazonlinux. If the image name is relative and
    does not have a slash, this field is empty."""

    volume_mounts: Optional[list[VolumeMount]] = Field(default=UNSET, alias="VolumeMounts")
    """Container volume mounts."""

    security_context: Optional[SecurityContext] = Field(default=UNSET, alias="SecurityContext")


class ContainerDict(TypedDict):
    container_runtime: NotRequired[str]
    id: NotRequired[str]
    name: NotRequired[str]
    image: NotRequired[str]
    image_prefix: NotRequired[str]
    volume_mounts: NotRequired[list[VolumeMountDict]]
    security_context: NotRequired[SecurityContextDict]
