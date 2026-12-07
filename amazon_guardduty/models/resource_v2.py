from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.resource_type_resource_v2 import ResourceTypeResourceV2OrStr
from .resource_data import ResourceData, ResourceDataDict
from .tag_model import TagModel, TagModelDict


class ResourceV2(SdkBaseModel):
    uid: str = Field(alias="Uid")
    """The unique identifier of the resource."""

    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The name of the resource."""

    account_id: Optional[str] = Field(default=UNSET, alias="AccountId")
    """The Amazon Web Services account ID to which the resource belongs."""

    resource_type: ResourceTypeResourceV2OrStr = Field(alias="ResourceType")
    """The type of the Amazon Web Services resource."""

    region: Optional[str] = Field(default=UNSET, alias="Region")
    """The Amazon Web Services Region where the resource belongs."""

    service: Optional[str] = Field(default=UNSET, alias="Service")
    """The Amazon Web Services service of the resource."""

    cloud_partition: Optional[str] = Field(default=UNSET, alias="CloudPartition")
    """The cloud partition within the Amazon Web Services Region to which the resource belongs."""

    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """Contains information about the tags associated with the resource."""

    data: Optional[ResourceData] = Field(default=UNSET, alias="Data")


class ResourceV2Dict(TypedDict):
    uid: str
    name: NotRequired[str]
    account_id: NotRequired[str]
    resource_type: ResourceTypeResourceV2OrStr
    region: NotRequired[str]
    service: NotRequired[str]
    cloud_partition: NotRequired[str]
    tags: NotRequired[list[TagModelDict]]
    data: NotRequired[ResourceDataDict]
