from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .tag_model import TagModel, TagModelDict


class EksClusterDetails(SdkBaseModel):
    name: Optional[str] = Field(default=UNSET, alias="Name")
    """EKS cluster name."""

    arn: Optional[str] = Field(default=UNSET, alias="Arn")
    """EKS cluster ARN."""

    vpc_id: Optional[str] = Field(default=UNSET, alias="VpcId")
    """The VPC ID to which the EKS cluster is attached."""

    status: Optional[str] = Field(default=UNSET, alias="Status")
    """The EKS cluster status."""

    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """The EKS cluster tags."""

    created_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreatedAt")
    """The timestamp when the EKS cluster was created."""


class EksClusterDetailsDict(TypedDict):
    name: NotRequired[str]
    arn: NotRequired[str]
    vpc_id: NotRequired[str]
    status: NotRequired[str]
    tags: NotRequired[list[TagModelDict]]
    created_at: NotRequired[RFC3339DateTime]
