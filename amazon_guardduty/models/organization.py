from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Organization(SdkBaseModel):
    asn: Optional[str] = Field(default=UNSET, alias="Asn")
    """The Autonomous System Number (ASN) of the internet provider of the remote IP address."""

    asn_org: Optional[str] = Field(default=UNSET, alias="AsnOrg")
    """The organization that registered this ASN."""

    isp: Optional[str] = Field(default=UNSET, alias="Isp")
    """The ISP information for the internet provider."""

    org: Optional[str] = Field(default=UNSET, alias="Org")
    """The name of the internet provider."""


class OrganizationDict(TypedDict):
    asn: NotRequired[str]
    asn_org: NotRequired[str]
    isp: NotRequired[str]
    org: NotRequired[str]
