from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .tag_model import TagModel, TagModelDict
from .vpc_config import VpcConfig, VpcConfigDict


class LambdaDetails(SdkBaseModel):
    function_arn: Optional[str] = Field(default=UNSET, alias="FunctionArn")
    """Amazon Resource Name (ARN) of the Lambda function."""

    function_name: Optional[str] = Field(default=UNSET, alias="FunctionName")
    """Name of the Lambda function."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """Description of the Lambda function."""

    last_modified_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LastModifiedAt")
    """The timestamp when the Lambda function was last modified. This field is in the UTC date string format
    (2023-03-22T19:37:20.168Z)."""

    revision_id: Optional[str] = Field(default=UNSET, alias="RevisionId")
    """The revision ID of the Lambda function version."""

    function_version: Optional[str] = Field(default=UNSET, alias="FunctionVersion")
    """The version of the Lambda function."""

    role: Optional[str] = Field(default=UNSET, alias="Role")
    """The execution role of the Lambda function."""

    vpc_config: Optional[VpcConfig] = Field(default=UNSET, alias="VpcConfig")
    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """A list of tags attached to this resource, listed in the format of key:value pair."""


class LambdaDetailsDict(TypedDict):
    function_arn: NotRequired[str]
    function_name: NotRequired[str]
    description: NotRequired[str]
    last_modified_at: NotRequired[RFC3339DateTime]
    revision_id: NotRequired[str]
    function_version: NotRequired[str]
    role: NotRequired[str]
    vpc_config: NotRequired[VpcConfigDict]
    tags: NotRequired[list[TagModelDict]]
