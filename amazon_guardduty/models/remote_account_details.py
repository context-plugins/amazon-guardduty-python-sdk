from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class RemoteAccountDetails(SdkBaseModel):
    account_id: Optional[str] = Field(default=UNSET, alias="AccountId")
    """The Amazon Web Services account ID of the remote API caller."""

    affiliated: Optional[bool] = Field(default=UNSET, alias="Affiliated")
    """Details on whether the Amazon Web Services account of the remote API caller is related to your GuardDuty
    environment. If this value is True the API caller is affiliated to your account in some way. If it is False the API
    caller is from outside your environment."""

    aws_service_name: Optional[str] = Field(default=UNSET, alias="AwsServiceName")
    """If the remote account belongs to an Amazon Web Services service, this field indicates which service the remote
    account belongs to."""


class RemoteAccountDetailsDict(TypedDict):
    account_id: NotRequired[str]
    affiliated: NotRequired[bool]
    aws_service_name: NotRequired[str]
