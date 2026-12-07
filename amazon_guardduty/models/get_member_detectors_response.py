from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .member_data_source_configuration import MemberDataSourceConfiguration, MemberDataSourceConfigurationDict
from .unprocessed_account import UnprocessedAccount, UnprocessedAccountDict


class GetMemberDetectorsResponse(SdkBaseModel):
    member_data_source_configurations: list[MemberDataSourceConfiguration] = Field(
        alias="MemberDataSourceConfigurations"
    )
    """An object that describes which data sources are enabled for a member account."""

    unprocessed_accounts: list[UnprocessedAccount] = Field(alias="UnprocessedAccounts")
    """A list of member account IDs that were unable to be processed along with an explanation for why they were not
    processed."""


class GetMemberDetectorsResponseDict(TypedDict):
    member_data_source_configurations: list[MemberDataSourceConfigurationDict]
    unprocessed_accounts: list[UnprocessedAccountDict]
