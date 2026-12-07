from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .resource import Resource, ResourceDict
from .service import Service, ServiceDict


class Finding(SdkBaseModel):
    account_id: str = Field(alias="AccountId")
    """The ID of the account in which the finding was generated."""

    arn: str = Field(alias="Arn")
    """The ARN of the finding."""

    confidence: Optional[float] = Field(default=UNSET, alias="Confidence")
    """The confidence score for the finding."""

    created_at: str = Field(alias="CreatedAt")
    """The time and date when the finding was created."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """The description of the finding."""

    id: str = Field(alias="Id")
    """The ID of the finding."""

    partition: Optional[str] = Field(default=UNSET, alias="Partition")
    """The partition associated with the finding."""

    region: str = Field(alias="Region")
    """The Region where the finding was generated. For findings generated from Global Service Events, the Region value
    in the finding might differ from the Region where GuardDuty identifies the potential threat. For more information,
    see How GuardDuty handles Amazon Web Services CloudTrail global events in the Amazon GuardDuty User Guide."""

    resource: Resource = Field(alias="Resource")
    schema_version: str = Field(alias="SchemaVersion")
    """The version of the schema used for the finding."""

    service: Optional[Service] = Field(default=UNSET, alias="Service")
    severity: float = Field(alias="Severity")
    """The severity of the finding."""

    title: Optional[str] = Field(default=UNSET, alias="Title")
    """The title of the finding."""

    type_: str = Field(alias="Type")
    """The type of finding."""

    updated_at: str = Field(alias="UpdatedAt")
    """The time and date when the finding was last updated."""

    associated_attack_sequence_arn: Optional[str] = Field(default=UNSET, alias="AssociatedAttackSequenceArn")
    """Amazon Resource Name (ARN) associated with the attack sequence finding."""

    custom_detection_rule_name: Optional[str] = Field(default=UNSET, alias="CustomDetectionRuleName")
    """The name of the custom detection rule that generated this finding."""


class FindingDict(TypedDict):
    account_id: str
    arn: str
    confidence: NotRequired[float]
    created_at: str
    description: NotRequired[str]
    id: str
    partition: NotRequired[str]
    region: str
    resource: ResourceDict
    schema_version: str
    service: NotRequired[ServiceDict]
    severity: float
    title: NotRequired[str]
    type_: str
    updated_at: str
    associated_attack_sequence_arn: NotRequired[str]
    custom_detection_rule_name: NotRequired[str]
