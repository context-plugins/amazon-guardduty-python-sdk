from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ContainerFindingResource(SdkBaseModel):
    image: str = Field(alias="Image")
    """The container image information, including the image name and tag used to run the container that was involved in
    the finding."""

    image_uid: Optional[str] = Field(default=UNSET, alias="ImageUid")
    """The unique ID associated with the container image."""


class ContainerFindingResourceDict(TypedDict):
    image: str
    image_uid: NotRequired[str]
