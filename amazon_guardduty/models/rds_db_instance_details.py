from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .tag_model import TagModel, TagModelDict


class RdsDbInstanceDetails(SdkBaseModel):
    db_instance_identifier: Optional[str] = Field(default=UNSET, alias="DbInstanceIdentifier")
    """The identifier associated to the database instance that was involved in the finding."""

    engine: Optional[str] = Field(default=UNSET, alias="Engine")
    """The database engine of the database instance involved in the finding."""

    engine_version: Optional[str] = Field(default=UNSET, alias="EngineVersion")
    """The version of the database engine that was involved in the finding."""

    db_cluster_identifier: Optional[str] = Field(default=UNSET, alias="DbClusterIdentifier")
    """The identifier of the database cluster that contains the database instance ID involved in the finding."""

    db_instance_arn: Optional[str] = Field(default=UNSET, alias="DbInstanceArn")
    """The Amazon Resource Name (ARN) that identifies the database instance involved in the finding."""

    dbi_resource_id: Optional[str] = Field(default=UNSET, alias="DbiResourceId")
    """The unique ID of the database resource involved in the activity that prompted GuardDuty to generate the
    finding."""

    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """Information about the tag key-value pairs."""


class RdsDbInstanceDetailsDict(TypedDict):
    db_instance_identifier: NotRequired[str]
    engine: NotRequired[str]
    engine_version: NotRequired[str]
    db_cluster_identifier: NotRequired[str]
    db_instance_arn: NotRequired[str]
    dbi_resource_id: NotRequired[str]
    tags: NotRequired[list[TagModelDict]]
