from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DnsRequestAction(SdkBaseModel):
    domain: Optional[str] = Field(default=UNSET, alias="Domain")
    """The domain information for the DNS query."""

    protocol: Optional[str] = Field(default=UNSET, alias="Protocol")
    """The network connection protocol observed in the activity that prompted GuardDuty to generate the finding."""

    blocked: Optional[bool] = Field(default=UNSET, alias="Blocked")
    """Indicates whether the targeted port is blocked."""

    domain_with_suffix: Optional[str] = Field(default=UNSET, alias="DomainWithSuffix")
    """The second and top level domain involved in the activity that potentially prompted GuardDuty to generate this
    finding. For a list of top-level and second-level domains, see public suffix list."""

    vpc_owner_account_id: Optional[str] = Field(default=UNSET, alias="VpcOwnerAccountId")
    """The Amazon Web Services account ID that owns the VPC through which the DNS request was made."""


class DnsRequestActionDict(TypedDict):
    domain: NotRequired[str]
    protocol: NotRequired[str]
    blocked: NotRequired[bool]
    domain_with_suffix: NotRequired[str]
    vpc_owner_account_id: NotRequired[str]
