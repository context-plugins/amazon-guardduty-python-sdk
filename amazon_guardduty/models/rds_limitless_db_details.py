from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .tag_model import TagModel, TagModelDict


class RdsLimitlessDbDetails(SdkBaseModel):
    db_shard_group_identifier: Optional[str] = Field(default=UNSET, alias="DbShardGroupIdentifier")
    """The name associated with the Limitless DB shard group."""

    db_shard_group_resource_id: Optional[str] = Field(default=UNSET, alias="DbShardGroupResourceId")
    """The resource identifier of the DB shard group within the Limitless Database."""

    db_shard_group_arn: Optional[str] = Field(default=UNSET, alias="DbShardGroupArn")
    """The Amazon Resource Name (ARN) that identifies the DB shard group."""

    engine: Optional[str] = Field(default=UNSET, alias="Engine")
    """The database engine of the database instance involved in the finding."""

    engine_version: Optional[str] = Field(default=UNSET, alias="EngineVersion")
    """The version of the database engine."""

    db_cluster_identifier: Optional[str] = Field(default=UNSET, alias="DbClusterIdentifier")
    """The name of the database cluster that is a part of the Limitless Database."""

    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """Information about the tag key-value pair."""


class RdsLimitlessDbDetailsDict(TypedDict):
    db_shard_group_identifier: NotRequired[str]
    db_shard_group_resource_id: NotRequired[str]
    db_shard_group_arn: NotRequired[str]
    engine: NotRequired[str]
    engine_version: NotRequired[str]
    db_cluster_identifier: NotRequired[str]
    tags: NotRequired[list[TagModelDict]]
