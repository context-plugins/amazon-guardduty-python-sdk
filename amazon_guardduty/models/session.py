from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.mfa_status import MfaStatusOrStr


class Session(SdkBaseModel):
    uid: Optional[str] = Field(default=UNSET, alias="Uid")
    """The unique identifier of the session."""

    mfa_status: Optional[MfaStatusOrStr] = Field(default=UNSET, alias="MfaStatus")
    """Indicates whether or not multi-factor authencation (MFA) was used during authentication. In Amazon Web Services
    CloudTrail, you can find this value as userIdentity.sessionContext.attributes.mfaAuthenticated."""

    created_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreatedTime")
    """The timestamp for when the session was created. In Amazon Web Services CloudTrail, you can find this value as
    userIdentity.sessionContext.attributes.creationDate."""

    issuer: Optional[str] = Field(default=UNSET, alias="Issuer")
    """Identifier of the session issuer. In Amazon Web Services CloudTrail, you can find this value as
    userIdentity.sessionContext.sessionIssuer.arn."""


class SessionDict(TypedDict):
    uid: NotRequired[str]
    mfa_status: NotRequired[MfaStatusOrStr]
    created_time: NotRequired[RFC3339DateTime]
    issuer: NotRequired[str]
