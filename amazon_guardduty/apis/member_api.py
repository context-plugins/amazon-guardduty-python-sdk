from __future__ import annotations

from uuid import UUID, uuid4

from ..auth import AsyncAuthSchemes, AuthSchemes
from ..core import (
    ApiResult,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    RawClient,
    RequestOptionsOrDict,
    SecuredRawResponse,
    async_json_decoder,
    json_body,
    json_decoder,
    param,
    unwrap,
)
from ..errors.create_members2_error import CreateMembers2ErrorBody, create_members2_error_mapper
from ..errors.delete_members2_error import DeleteMembers2ErrorBody, delete_members2_error_mapper
from ..errors.disassociate_members2_error import DisassociateMembers2ErrorBody, disassociate_members2_error_mapper
from ..errors.get_member_detectors2_error import GetMemberDetectors2ErrorBody, get_member_detectors2_error_mapper
from ..errors.get_members2_error import GetMembers2ErrorBody, get_members2_error_mapper
from ..errors.invite_members2_error import InviteMembers2ErrorBody, invite_members2_error_mapper
from ..errors.list_members2_error import ListMembers2ErrorBody, list_members2_error_mapper
from ..errors.start_monitoring_members2_error import (
    StartMonitoringMembers2ErrorBody,
    start_monitoring_members2_error_mapper,
)
from ..errors.stop_monitoring_members2_error import (
    StopMonitoringMembers2ErrorBody,
    stop_monitoring_members2_error_mapper,
)
from ..errors.update_member_detectors2_error import (
    UpdateMemberDetectors2ErrorBody,
    update_member_detectors2_error_mapper,
)
from ..models.create_members_response import CreateMembersResponse
from ..models.delete_members_response import DeleteMembersResponse
from ..models.detector_member_delete_request import DetectorMemberDeleteRequest, DetectorMemberDeleteRequestDict
from ..models.detector_member_detector_get_request import (
    DetectorMemberDetectorGetRequest,
    DetectorMemberDetectorGetRequestDict,
)
from ..models.detector_member_detector_update_request import (
    DetectorMemberDetectorUpdateRequest,
    DetectorMemberDetectorUpdateRequestDict,
)
from ..models.detector_member_disassociate_request import (
    DetectorMemberDisassociateRequest,
    DetectorMemberDisassociateRequestDict,
)
from ..models.detector_member_get_request import DetectorMemberGetRequest, DetectorMemberGetRequestDict
from ..models.detector_member_invite_request import DetectorMemberInviteRequest, DetectorMemberInviteRequestDict
from ..models.detector_member_request import DetectorMemberRequest, DetectorMemberRequestDict
from ..models.detector_member_start_request import DetectorMemberStartRequest, DetectorMemberStartRequestDict
from ..models.detector_member_stop_request import DetectorMemberStopRequest, DetectorMemberStopRequestDict
from ..models.disassociate_members_response import DisassociateMembersResponse
from ..models.get_member_detectors_response import GetMemberDetectorsResponse
from ..models.get_members_response import GetMembersResponse
from ..models.invite_members_response import InviteMembersResponse
from ..models.list_members_response import ListMembersResponse
from ..models.start_monitoring_members_response import StartMonitoringMembersResponse
from ..models.stop_monitoring_members_response import StopMonitoringMembersResponse
from ..models.update_member_detectors_response import UpdateMemberDetectorsResponse
from ..server.server import Server


class MemberApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = MemberApiWithRawResponse(client, server, auth)

    def create_members2(
        self,
        detector_id: str,
        *,
        body: DetectorMemberRequest | DetectorMemberRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateMembersResponse:
        """Creates member accounts of the current Amazon Web Services account by specifying a list of Amazon Web
        Services account IDs. This step is a prerequisite for managing the associated member accounts either by
        invitation or through an organization. As a delegated administrator, using CreateMembers will enable GuardDuty
        in the added member accounts, with the exception of the organization delegated administrator account. A
        delegated administrator must enable GuardDuty prior to being added as a member. When you use CreateMembers as an
        Organizations delegated administrator, GuardDuty applies your organization's auto-enable settings to the member
        accounts in this request, irrespective of the accounts being new or existing members. For more information about
        the existing auto-enable settings for your organization, see DescribeOrganizationConfiguration. If you
        disassociate a member account that was added by invitation, the member account details obtained from this API,
        including the associated email addresses, will be retained. This is done so that the delegated administrator can
        invoke the InviteMembers API without the need to invoke the CreateMembers API again. To remove the details
        associa

        Args:
            detector_id: The unique ID of the detector of the GuardDuty account for which you want to associate member
                accounts. To find the detectorId in the current Region, see the Settings page in the GuardDuty console,
                or run the ListDetectors API.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException InternalServerErrorException ``error`` is ``BadRequestException |
                InternalServerErrorException | RawError``."""
        return unwrap(self._with_raw_response.create_members2(detector_id, body=body, request_options=request_options))

    def delete_members2(
        self,
        detector_id: str,
        *,
        body: DetectorMemberDeleteRequest | DetectorMemberDeleteRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> DeleteMembersResponse:
        """Deletes GuardDuty member accounts (to the current GuardDuty administrator account) specified by the account
        IDs. With autoEnableOrganizationMembers configuration for your organization set to ALL, you'll receive an error
        if you attempt to disable GuardDuty for a member account in your organization.

        Args:
            detector_id: The unique ID of the detector of the GuardDuty account whose members you want to delete. To
                find the detectorId in the current Region, see the Settings page in the GuardDuty console, or run the
                ListDetectors API.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException InternalServerErrorException ``error`` is ``BadRequestException |
                InternalServerErrorException | RawError``."""
        return unwrap(self._with_raw_response.delete_members2(detector_id, body=body, request_options=request_options))

    def disassociate_members2(
        self,
        detector_id: str,
        *,
        body: DetectorMemberDisassociateRequest | DetectorMemberDisassociateRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> DisassociateMembersResponse:
        """Disassociates GuardDuty member accounts (from the current administrator account) specified by the account
        IDs. When you disassociate an invited member from a GuardDuty delegated administrator, the member account
        details obtained from the CreateMembers API, including the associated email addresses, are retained. This is
        done so that the delegated administrator can invoke the InviteMembers API without the need to invoke the
        CreateMembers API again. To remove the details associated with a member account, the delegated administrator
        must invoke the DeleteMembers API. With autoEnableOrganizationMembers configuration for your organization set to
        ALL, you'll receive an error if you attempt to disassociate a member account before removing them from your
        organization. If you disassociate a member account that was added by invitation, the member account details
        obtained from this API, including the associated email addresses, will be retained. This is done so that the
        delegated administrator can invoke the InviteMembers API without the need to invoke the CreateMembers API again.
        To remove the details associated with a member account, the delegated administrator must invoke the
        DeleteMembers

        Args:
            detector_id: The unique ID of the detector of the GuardDuty account whose members you want to disassociate
                from the administrator account.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException InternalServerErrorException ``error`` is ``BadRequestException |
                InternalServerErrorException | RawError``."""
        return unwrap(
            self._with_raw_response.disassociate_members2(detector_id, body=body, request_options=request_options)
        )

    def get_member_detectors2(
        self,
        detector_id: str,
        *,
        body: DetectorMemberDetectorGetRequest | DetectorMemberDetectorGetRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetMemberDetectorsResponse:
        """Describes which data sources are enabled for the member account's detector. There might be regional
        differences because some data sources might not be available in all the Amazon Web Services Regions where
        GuardDuty is presently supported. For more information, see Regions and endpoints.

        Args:
            detector_id: The detector ID for the administrator account. To find the detectorId in the current Region,
                see the Settings page in the GuardDuty console, or run the ListDetectors API.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException InternalServerErrorException ``error`` is ``BadRequestException |
                InternalServerErrorException | RawError``."""
        return unwrap(
            self._with_raw_response.get_member_detectors2(detector_id, body=body, request_options=request_options)
        )

    def get_members2(
        self,
        detector_id: str,
        *,
        body: DetectorMemberGetRequest | DetectorMemberGetRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetMembersResponse:
        """Retrieves GuardDuty member accounts (of the current GuardDuty administrator account) specified by the account
        IDs.

        Args:
            detector_id: The unique ID of the detector of the GuardDuty account whose members you want to retrieve. To
                find the detectorId in the current Region, see the Settings page in the GuardDuty console, or run the
                ListDetectors API.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException InternalServerErrorException ``error`` is ``BadRequestException |
                InternalServerErrorException | RawError``."""
        return unwrap(self._with_raw_response.get_members2(detector_id, body=body, request_options=request_options))

    def invite_members2(
        self,
        detector_id: str,
        *,
        body: DetectorMemberInviteRequest | DetectorMemberInviteRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> InviteMembersResponse:
        """Invites Amazon Web Services accounts to become members of an organization administered by the Amazon Web
        Services account that invokes this API. If you are using Amazon Web Services Organizations to manage your
        GuardDuty environment, this step is not needed. For more information, see Managing accounts with organizations.
        To invite Amazon Web Services accounts, the first step is to ensure that GuardDuty has been enabled in the
        potential member accounts. You can now invoke this API to add accounts by invitation. The invited accounts can
        either accept or decline the invitation from their GuardDuty accounts. Each invited Amazon Web Services account
        can choose to accept the invitation from only one Amazon Web Services account. For more information, see
        Managing GuardDuty accounts by invitation. After the invite has been accepted and you choose to disassociate a
        member account (by using DisassociateMembers) from your account, the details of the member account obtained by
        invoking CreateMembers, including the associated email addresses, will be retained. This is done so that you can
        invoke InviteMembers without the need to invoke CreateMembers again. To remove the details associated with

        Args:
            detector_id: The unique ID of the detector of the GuardDuty account with which you want to invite members.
                To find the detectorId in the current Region, see the Settings page in the GuardDuty console, or run the
                ListDetectors API.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException InternalServerErrorException ``error`` is ``BadRequestException |
                InternalServerErrorException | RawError``."""
        return unwrap(self._with_raw_response.invite_members2(detector_id, body=body, request_options=request_options))

    def list_members2(
        self,
        detector_id: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        only_associated: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListMembersResponse:
        """Lists details about all member accounts for the current GuardDuty administrator account.

        Args:
            detector_id: The unique ID of the detector that is associated with the member. To find the detectorId in the
                current Region, see the Settings page in the GuardDuty console, or run the ListDetectors API.
            max_results: You can use this parameter to indicate the maximum number of items you want in the response.
                The default value is 50. The maximum value is 50.
            next_token: You can use this parameter when paginating results. Set the value of this parameter to null on
                your first call to the list action. For subsequent calls to the action, fill nextToken in the request
                with the value of NextToken from the previous response to continue listing data.
            only_associated: Specifies whether to only return associated members or to return all members (including
                members who haven't been invited yet or have been disassociated). Member accounts must have been
                previously associated with the GuardDuty administrator account using Create Members .
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException InternalServerErrorException ``error`` is ``BadRequestException |
                InternalServerErrorException | RawError``."""
        return unwrap(
            self._with_raw_response.list_members2(
                detector_id,
                max_results=max_results,
                next_token=next_token,
                only_associated=only_associated,
                request_options=request_options,
            ),
        )

    def start_monitoring_members2(
        self,
        detector_id: str,
        *,
        body: DetectorMemberStartRequest | DetectorMemberStartRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> StartMonitoringMembersResponse:
        """Turns on GuardDuty monitoring of the specified member accounts. Use this operation to restart monitoring of
        accounts that you stopped monitoring with the StopMonitoringMembers operation.

        Args:
            detector_id: The unique ID of the detector of the GuardDuty administrator account associated with the member
                accounts to monitor. To find the detectorId in the current Region, see the Settings page in the
                GuardDuty console, or run the ListDetectors API.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException InternalServerErrorException ``error`` is ``BadRequestException |
                InternalServerErrorException | RawError``."""
        return unwrap(
            self._with_raw_response.start_monitoring_members2(detector_id, body=body, request_options=request_options)
        )

    def stop_monitoring_members2(
        self,
        detector_id: str,
        *,
        body: DetectorMemberStopRequest | DetectorMemberStopRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> StopMonitoringMembersResponse:
        """Stops GuardDuty monitoring for the specified member accounts. Use the StartMonitoringMembers operation to
        restart monitoring for those accounts. With autoEnableOrganizationMembers configuration for your organization
        set to ALL, you'll receive an error if you attempt to stop monitoring the member accounts in your organization.

        Args:
            detector_id: The unique ID of the detector associated with the GuardDuty administrator account that is
                monitoring member accounts. To find the detectorId in the current Region, see the Settings page in the
                GuardDuty console, or run the ListDetectors API.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException InternalServerErrorException ``error`` is ``BadRequestException |
                InternalServerErrorException | RawError``."""
        return unwrap(
            self._with_raw_response.stop_monitoring_members2(detector_id, body=body, request_options=request_options)
        )

    def update_member_detectors2(
        self,
        detector_id: str,
        *,
        body: DetectorMemberDetectorUpdateRequest | DetectorMemberDetectorUpdateRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UpdateMemberDetectorsResponse:
        """Contains information on member accounts to be updated. Specifying both EKS Runtime Monitoring
        (EKS_RUNTIME_MONITORING) and Runtime Monitoring (RUNTIME_MONITORING) will cause an error. You can add only one
        of these two features because Runtime Monitoring already includes the threat detection for Amazon EKS resources.
        For more information, see Runtime Monitoring. There might be regional differences because some data sources
        might not be available in all the Amazon Web Services Regions where GuardDuty is presently supported. For more
        information, see Regions and endpoints.

        Args:
            detector_id: The detector ID of the administrator account. To find the detectorId in the current Region, see
                the Settings page in the GuardDuty console, or run the ListDetectors API.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException InternalServerErrorException ``error`` is ``BadRequestException |
                InternalServerErrorException | RawError``."""
        return unwrap(
            self._with_raw_response.update_member_detectors2(detector_id, body=body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> MemberApiWithRawResponse:
        return self._with_raw_response


class AsyncMemberApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncMemberApiWithRawResponse(client, server, auth)

    async def create_members2(
        self,
        detector_id: str,
        *,
        body: DetectorMemberRequest | DetectorMemberRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateMembersResponse:
        """Creates member accounts of the current Amazon Web Services account by specifying a list of Amazon Web
        Services account IDs. This step is a prerequisite for managing the associated member accounts either by
        invitation or through an organization. As a delegated administrator, using CreateMembers will enable GuardDuty
        in the added member accounts, with the exception of the organization delegated administrator account. A
        delegated administrator must enable GuardDuty prior to being added as a member. When you use CreateMembers as an
        Organizations delegated administrator, GuardDuty applies your organization's auto-enable settings to the member
        accounts in this request, irrespective of the accounts being new or existing members. For more information about
        the existing auto-enable settings for your organization, see DescribeOrganizationConfiguration. If you
        disassociate a member account that was added by invitation, the member account details obtained from this API,
        including the associated email addresses, will be retained. This is done so that the delegated administrator can
        invoke the InviteMembers API without the need to invoke the CreateMembers API again. To remove the details
        associa

        Args:
            detector_id: The unique ID of the detector of the GuardDuty account for which you want to associate member
                accounts. To find the detectorId in the current Region, see the Settings page in the GuardDuty console,
                or run the ListDetectors API.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException InternalServerErrorException ``error`` is ``BadRequestException |
                InternalServerErrorException | RawError``."""
        return unwrap(
            await self._with_raw_response.create_members2(detector_id, body=body, request_options=request_options)
        )

    async def delete_members2(
        self,
        detector_id: str,
        *,
        body: DetectorMemberDeleteRequest | DetectorMemberDeleteRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> DeleteMembersResponse:
        """Deletes GuardDuty member accounts (to the current GuardDuty administrator account) specified by the account
        IDs. With autoEnableOrganizationMembers configuration for your organization set to ALL, you'll receive an error
        if you attempt to disable GuardDuty for a member account in your organization.

        Args:
            detector_id: The unique ID of the detector of the GuardDuty account whose members you want to delete. To
                find the detectorId in the current Region, see the Settings page in the GuardDuty console, or run the
                ListDetectors API.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException InternalServerErrorException ``error`` is ``BadRequestException |
                InternalServerErrorException | RawError``."""
        return unwrap(
            await self._with_raw_response.delete_members2(detector_id, body=body, request_options=request_options)
        )

    async def disassociate_members2(
        self,
        detector_id: str,
        *,
        body: DetectorMemberDisassociateRequest | DetectorMemberDisassociateRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> DisassociateMembersResponse:
        """Disassociates GuardDuty member accounts (from the current administrator account) specified by the account
        IDs. When you disassociate an invited member from a GuardDuty delegated administrator, the member account
        details obtained from the CreateMembers API, including the associated email addresses, are retained. This is
        done so that the delegated administrator can invoke the InviteMembers API without the need to invoke the
        CreateMembers API again. To remove the details associated with a member account, the delegated administrator
        must invoke the DeleteMembers API. With autoEnableOrganizationMembers configuration for your organization set to
        ALL, you'll receive an error if you attempt to disassociate a member account before removing them from your
        organization. If you disassociate a member account that was added by invitation, the member account details
        obtained from this API, including the associated email addresses, will be retained. This is done so that the
        delegated administrator can invoke the InviteMembers API without the need to invoke the CreateMembers API again.
        To remove the details associated with a member account, the delegated administrator must invoke the
        DeleteMembers

        Args:
            detector_id: The unique ID of the detector of the GuardDuty account whose members you want to disassociate
                from the administrator account.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException InternalServerErrorException ``error`` is ``BadRequestException |
                InternalServerErrorException | RawError``."""
        return unwrap(
            await self._with_raw_response.disassociate_members2(detector_id, body=body, request_options=request_options)
        )

    async def get_member_detectors2(
        self,
        detector_id: str,
        *,
        body: DetectorMemberDetectorGetRequest | DetectorMemberDetectorGetRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetMemberDetectorsResponse:
        """Describes which data sources are enabled for the member account's detector. There might be regional
        differences because some data sources might not be available in all the Amazon Web Services Regions where
        GuardDuty is presently supported. For more information, see Regions and endpoints.

        Args:
            detector_id: The detector ID for the administrator account. To find the detectorId in the current Region,
                see the Settings page in the GuardDuty console, or run the ListDetectors API.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException InternalServerErrorException ``error`` is ``BadRequestException |
                InternalServerErrorException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_member_detectors2(detector_id, body=body, request_options=request_options)
        )

    async def get_members2(
        self,
        detector_id: str,
        *,
        body: DetectorMemberGetRequest | DetectorMemberGetRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetMembersResponse:
        """Retrieves GuardDuty member accounts (of the current GuardDuty administrator account) specified by the account
        IDs.

        Args:
            detector_id: The unique ID of the detector of the GuardDuty account whose members you want to retrieve. To
                find the detectorId in the current Region, see the Settings page in the GuardDuty console, or run the
                ListDetectors API.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException InternalServerErrorException ``error`` is ``BadRequestException |
                InternalServerErrorException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_members2(detector_id, body=body, request_options=request_options)
        )

    async def invite_members2(
        self,
        detector_id: str,
        *,
        body: DetectorMemberInviteRequest | DetectorMemberInviteRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> InviteMembersResponse:
        """Invites Amazon Web Services accounts to become members of an organization administered by the Amazon Web
        Services account that invokes this API. If you are using Amazon Web Services Organizations to manage your
        GuardDuty environment, this step is not needed. For more information, see Managing accounts with organizations.
        To invite Amazon Web Services accounts, the first step is to ensure that GuardDuty has been enabled in the
        potential member accounts. You can now invoke this API to add accounts by invitation. The invited accounts can
        either accept or decline the invitation from their GuardDuty accounts. Each invited Amazon Web Services account
        can choose to accept the invitation from only one Amazon Web Services account. For more information, see
        Managing GuardDuty accounts by invitation. After the invite has been accepted and you choose to disassociate a
        member account (by using DisassociateMembers) from your account, the details of the member account obtained by
        invoking CreateMembers, including the associated email addresses, will be retained. This is done so that you can
        invoke InviteMembers without the need to invoke CreateMembers again. To remove the details associated with

        Args:
            detector_id: The unique ID of the detector of the GuardDuty account with which you want to invite members.
                To find the detectorId in the current Region, see the Settings page in the GuardDuty console, or run the
                ListDetectors API.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException InternalServerErrorException ``error`` is ``BadRequestException |
                InternalServerErrorException | RawError``."""
        return unwrap(
            await self._with_raw_response.invite_members2(detector_id, body=body, request_options=request_options)
        )

    async def list_members2(
        self,
        detector_id: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        only_associated: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListMembersResponse:
        """Lists details about all member accounts for the current GuardDuty administrator account.

        Args:
            detector_id: The unique ID of the detector that is associated with the member. To find the detectorId in the
                current Region, see the Settings page in the GuardDuty console, or run the ListDetectors API.
            max_results: You can use this parameter to indicate the maximum number of items you want in the response.
                The default value is 50. The maximum value is 50.
            next_token: You can use this parameter when paginating results. Set the value of this parameter to null on
                your first call to the list action. For subsequent calls to the action, fill nextToken in the request
                with the value of NextToken from the previous response to continue listing data.
            only_associated: Specifies whether to only return associated members or to return all members (including
                members who haven't been invited yet or have been disassociated). Member accounts must have been
                previously associated with the GuardDuty administrator account using Create Members .
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException InternalServerErrorException ``error`` is ``BadRequestException |
                InternalServerErrorException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_members2(
                detector_id,
                max_results=max_results,
                next_token=next_token,
                only_associated=only_associated,
                request_options=request_options,
            ),
        )

    async def start_monitoring_members2(
        self,
        detector_id: str,
        *,
        body: DetectorMemberStartRequest | DetectorMemberStartRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> StartMonitoringMembersResponse:
        """Turns on GuardDuty monitoring of the specified member accounts. Use this operation to restart monitoring of
        accounts that you stopped monitoring with the StopMonitoringMembers operation.

        Args:
            detector_id: The unique ID of the detector of the GuardDuty administrator account associated with the member
                accounts to monitor. To find the detectorId in the current Region, see the Settings page in the
                GuardDuty console, or run the ListDetectors API.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException InternalServerErrorException ``error`` is ``BadRequestException |
                InternalServerErrorException | RawError``."""
        return unwrap(
            await self._with_raw_response.start_monitoring_members2(
                detector_id, body=body, request_options=request_options
            ),
        )

    async def stop_monitoring_members2(
        self,
        detector_id: str,
        *,
        body: DetectorMemberStopRequest | DetectorMemberStopRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> StopMonitoringMembersResponse:
        """Stops GuardDuty monitoring for the specified member accounts. Use the StartMonitoringMembers operation to
        restart monitoring for those accounts. With autoEnableOrganizationMembers configuration for your organization
        set to ALL, you'll receive an error if you attempt to stop monitoring the member accounts in your organization.

        Args:
            detector_id: The unique ID of the detector associated with the GuardDuty administrator account that is
                monitoring member accounts. To find the detectorId in the current Region, see the Settings page in the
                GuardDuty console, or run the ListDetectors API.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException InternalServerErrorException ``error`` is ``BadRequestException |
                InternalServerErrorException | RawError``."""
        return unwrap(
            await self._with_raw_response.stop_monitoring_members2(
                detector_id, body=body, request_options=request_options
            ),
        )

    async def update_member_detectors2(
        self,
        detector_id: str,
        *,
        body: DetectorMemberDetectorUpdateRequest | DetectorMemberDetectorUpdateRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UpdateMemberDetectorsResponse:
        """Contains information on member accounts to be updated. Specifying both EKS Runtime Monitoring
        (EKS_RUNTIME_MONITORING) and Runtime Monitoring (RUNTIME_MONITORING) will cause an error. You can add only one
        of these two features because Runtime Monitoring already includes the threat detection for Amazon EKS resources.
        For more information, see Runtime Monitoring. There might be regional differences because some data sources
        might not be available in all the Amazon Web Services Regions where GuardDuty is presently supported. For more
        information, see Regions and endpoints.

        Args:
            detector_id: The detector ID of the administrator account. To find the detectorId in the current Region, see
                the Settings page in the GuardDuty console, or run the ListDetectors API.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException InternalServerErrorException ``error`` is ``BadRequestException |
                InternalServerErrorException | RawError``."""
        return unwrap(
            await self._with_raw_response.update_member_detectors2(
                detector_id, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncMemberApiWithRawResponse:
        return self._with_raw_response


class MemberApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_members2(
        self,
        detector_id: str,
        *,
        body: DetectorMemberRequest | DetectorMemberRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateMembersResponse, CreateMembers2ErrorBody]:
        """Creates member accounts of the current Amazon Web Services account by specifying a list of Amazon Web
        Services account IDs. This step is a prerequisite for managing the associated member accounts either by
        invitation or through an organization. As a delegated administrator, using CreateMembers will enable GuardDuty
        in the added member accounts, with the exception of the organization delegated administrator account. A
        delegated administrator must enable GuardDuty prior to being added as a member. When you use CreateMembers as an
        Organizations delegated administrator, GuardDuty applies your organization's auto-enable settings to the member
        accounts in this request, irrespective of the accounts being new or existing members. For more information about
        the existing auto-enable settings for your organization, see DescribeOrganizationConfiguration. If you
        disassociate a member account that was added by invitation, the member account details obtained from this API,
        including the associated email addresses, will be retained. This is done so that the delegated administrator can
        invoke the InviteMembers API without the need to invoke the CreateMembers API again. To remove the details
        associa

        Args:
            detector_id: The unique ID of the detector of the GuardDuty account for which you want to associate member
                accounts. To find the detectorId in the current Region, see the Settings page in the GuardDuty console,
                or run the ListDetectors API.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/detector/{DetectorId}/member"),
            path_params=[param[str]("DetectorId", detector_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DetectorMemberRequest | DetectorMemberRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateMembersResponse],
            error_mapper=create_members2_error_mapper,
            request_options=request_options,
        )

    def delete_members2(
        self,
        detector_id: str,
        *,
        body: DetectorMemberDeleteRequest | DetectorMemberDeleteRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[DeleteMembersResponse, DeleteMembers2ErrorBody]:
        """Deletes GuardDuty member accounts (to the current GuardDuty administrator account) specified by the account
        IDs. With autoEnableOrganizationMembers configuration for your organization set to ALL, you'll receive an error
        if you attempt to disable GuardDuty for a member account in your organization.

        Args:
            detector_id: The unique ID of the detector of the GuardDuty account whose members you want to delete. To
                find the detectorId in the current Region, see the Settings page in the GuardDuty console, or run the
                ListDetectors API.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/detector/{DetectorId}/member/delete"),
            path_params=[param[str]("DetectorId", detector_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DetectorMemberDeleteRequest | DetectorMemberDeleteRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DeleteMembersResponse],
            error_mapper=delete_members2_error_mapper,
            request_options=request_options,
        )

    def disassociate_members2(
        self,
        detector_id: str,
        *,
        body: DetectorMemberDisassociateRequest | DetectorMemberDisassociateRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[DisassociateMembersResponse, DisassociateMembers2ErrorBody]:
        """Disassociates GuardDuty member accounts (from the current administrator account) specified by the account
        IDs. When you disassociate an invited member from a GuardDuty delegated administrator, the member account
        details obtained from the CreateMembers API, including the associated email addresses, are retained. This is
        done so that the delegated administrator can invoke the InviteMembers API without the need to invoke the
        CreateMembers API again. To remove the details associated with a member account, the delegated administrator
        must invoke the DeleteMembers API. With autoEnableOrganizationMembers configuration for your organization set to
        ALL, you'll receive an error if you attempt to disassociate a member account before removing them from your
        organization. If you disassociate a member account that was added by invitation, the member account details
        obtained from this API, including the associated email addresses, will be retained. This is done so that the
        delegated administrator can invoke the InviteMembers API without the need to invoke the CreateMembers API again.
        To remove the details associated with a member account, the delegated administrator must invoke the
        DeleteMembers

        Args:
            detector_id: The unique ID of the detector of the GuardDuty account whose members you want to disassociate
                from the administrator account.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/detector/{DetectorId}/member/disassociate"),
            path_params=[param[str]("DetectorId", detector_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DetectorMemberDisassociateRequest | DetectorMemberDisassociateRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DisassociateMembersResponse],
            error_mapper=disassociate_members2_error_mapper,
            request_options=request_options,
        )

    def get_member_detectors2(
        self,
        detector_id: str,
        *,
        body: DetectorMemberDetectorGetRequest | DetectorMemberDetectorGetRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetMemberDetectorsResponse, GetMemberDetectors2ErrorBody]:
        """Describes which data sources are enabled for the member account's detector. There might be regional
        differences because some data sources might not be available in all the Amazon Web Services Regions where
        GuardDuty is presently supported. For more information, see Regions and endpoints.

        Args:
            detector_id: The detector ID for the administrator account. To find the detectorId in the current Region,
                see the Settings page in the GuardDuty console, or run the ListDetectors API.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/detector/{DetectorId}/member/detector/get"),
            path_params=[param[str]("DetectorId", detector_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DetectorMemberDetectorGetRequest | DetectorMemberDetectorGetRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetMemberDetectorsResponse],
            error_mapper=get_member_detectors2_error_mapper,
            request_options=request_options,
        )

    def get_members2(
        self,
        detector_id: str,
        *,
        body: DetectorMemberGetRequest | DetectorMemberGetRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetMembersResponse, GetMembers2ErrorBody]:
        """Retrieves GuardDuty member accounts (of the current GuardDuty administrator account) specified by the account
        IDs.

        Args:
            detector_id: The unique ID of the detector of the GuardDuty account whose members you want to retrieve. To
                find the detectorId in the current Region, see the Settings page in the GuardDuty console, or run the
                ListDetectors API.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/detector/{DetectorId}/member/get"),
            path_params=[param[str]("DetectorId", detector_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DetectorMemberGetRequest | DetectorMemberGetRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetMembersResponse],
            error_mapper=get_members2_error_mapper,
            request_options=request_options,
        )

    def invite_members2(
        self,
        detector_id: str,
        *,
        body: DetectorMemberInviteRequest | DetectorMemberInviteRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[InviteMembersResponse, InviteMembers2ErrorBody]:
        """Invites Amazon Web Services accounts to become members of an organization administered by the Amazon Web
        Services account that invokes this API. If you are using Amazon Web Services Organizations to manage your
        GuardDuty environment, this step is not needed. For more information, see Managing accounts with organizations.
        To invite Amazon Web Services accounts, the first step is to ensure that GuardDuty has been enabled in the
        potential member accounts. You can now invoke this API to add accounts by invitation. The invited accounts can
        either accept or decline the invitation from their GuardDuty accounts. Each invited Amazon Web Services account
        can choose to accept the invitation from only one Amazon Web Services account. For more information, see
        Managing GuardDuty accounts by invitation. After the invite has been accepted and you choose to disassociate a
        member account (by using DisassociateMembers) from your account, the details of the member account obtained by
        invoking CreateMembers, including the associated email addresses, will be retained. This is done so that you can
        invoke InviteMembers without the need to invoke CreateMembers again. To remove the details associated with

        Args:
            detector_id: The unique ID of the detector of the GuardDuty account with which you want to invite members.
                To find the detectorId in the current Region, see the Settings page in the GuardDuty console, or run the
                ListDetectors API.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/detector/{DetectorId}/member/invite"),
            path_params=[param[str]("DetectorId", detector_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DetectorMemberInviteRequest | DetectorMemberInviteRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[InviteMembersResponse],
            error_mapper=invite_members2_error_mapper,
            request_options=request_options,
        )

    def list_members2(
        self,
        detector_id: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        only_associated: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListMembersResponse, ListMembers2ErrorBody]:
        """Lists details about all member accounts for the current GuardDuty administrator account.

        Args:
            detector_id: The unique ID of the detector that is associated with the member. To find the detectorId in the
                current Region, see the Settings page in the GuardDuty console, or run the ListDetectors API.
            max_results: You can use this parameter to indicate the maximum number of items you want in the response.
                The default value is 50. The maximum value is 50.
            next_token: You can use this parameter when paginating results. Set the value of this parameter to null on
                your first call to the list action. For subsequent calls to the action, fill nextToken in the request
                with the value of NextToken from the previous response to continue listing data.
            only_associated: Specifies whether to only return associated members or to return all members (including
                members who haven't been invited yet or have been disassociated). Member accounts must have been
                previously associated with the GuardDuty administrator account using Create Members .
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/detector/{DetectorId}/member"),
            path_params=[param[str]("DetectorId", detector_id)],
            query_params=[
                param[int | None]("maxResults", max_results),
                param[str | None]("nextToken", next_token),
                param[str | None]("onlyAssociated", only_associated),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListMembersResponse],
            error_mapper=list_members2_error_mapper,
            request_options=request_options,
        )

    def start_monitoring_members2(
        self,
        detector_id: str,
        *,
        body: DetectorMemberStartRequest | DetectorMemberStartRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[StartMonitoringMembersResponse, StartMonitoringMembers2ErrorBody]:
        """Turns on GuardDuty monitoring of the specified member accounts. Use this operation to restart monitoring of
        accounts that you stopped monitoring with the StopMonitoringMembers operation.

        Args:
            detector_id: The unique ID of the detector of the GuardDuty administrator account associated with the member
                accounts to monitor. To find the detectorId in the current Region, see the Settings page in the
                GuardDuty console, or run the ListDetectors API.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/detector/{DetectorId}/member/start"),
            path_params=[param[str]("DetectorId", detector_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DetectorMemberStartRequest | DetectorMemberStartRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[StartMonitoringMembersResponse],
            error_mapper=start_monitoring_members2_error_mapper,
            request_options=request_options,
        )

    def stop_monitoring_members2(
        self,
        detector_id: str,
        *,
        body: DetectorMemberStopRequest | DetectorMemberStopRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[StopMonitoringMembersResponse, StopMonitoringMembers2ErrorBody]:
        """Stops GuardDuty monitoring for the specified member accounts. Use the StartMonitoringMembers operation to
        restart monitoring for those accounts. With autoEnableOrganizationMembers configuration for your organization
        set to ALL, you'll receive an error if you attempt to stop monitoring the member accounts in your organization.

        Args:
            detector_id: The unique ID of the detector associated with the GuardDuty administrator account that is
                monitoring member accounts. To find the detectorId in the current Region, see the Settings page in the
                GuardDuty console, or run the ListDetectors API.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/detector/{DetectorId}/member/stop"),
            path_params=[param[str]("DetectorId", detector_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DetectorMemberStopRequest | DetectorMemberStopRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[StopMonitoringMembersResponse],
            error_mapper=stop_monitoring_members2_error_mapper,
            request_options=request_options,
        )

    def update_member_detectors2(
        self,
        detector_id: str,
        *,
        body: DetectorMemberDetectorUpdateRequest | DetectorMemberDetectorUpdateRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateMemberDetectorsResponse, UpdateMemberDetectors2ErrorBody]:
        """Contains information on member accounts to be updated. Specifying both EKS Runtime Monitoring
        (EKS_RUNTIME_MONITORING) and Runtime Monitoring (RUNTIME_MONITORING) will cause an error. You can add only one
        of these two features because Runtime Monitoring already includes the threat detection for Amazon EKS resources.
        For more information, see Runtime Monitoring. There might be regional differences because some data sources
        might not be available in all the Amazon Web Services Regions where GuardDuty is presently supported. For more
        information, see Regions and endpoints.

        Args:
            detector_id: The detector ID of the administrator account. To find the detectorId in the current Region, see
                the Settings page in the GuardDuty console, or run the ListDetectors API.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/detector/{DetectorId}/member/detector/update"),
            path_params=[param[str]("DetectorId", detector_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DetectorMemberDetectorUpdateRequest | DetectorMemberDetectorUpdateRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[UpdateMemberDetectorsResponse],
            error_mapper=update_member_detectors2_error_mapper,
            request_options=request_options,
        )


class AsyncMemberApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_members2(
        self,
        detector_id: str,
        *,
        body: DetectorMemberRequest | DetectorMemberRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateMembersResponse, CreateMembers2ErrorBody]:
        """Creates member accounts of the current Amazon Web Services account by specifying a list of Amazon Web
        Services account IDs. This step is a prerequisite for managing the associated member accounts either by
        invitation or through an organization. As a delegated administrator, using CreateMembers will enable GuardDuty
        in the added member accounts, with the exception of the organization delegated administrator account. A
        delegated administrator must enable GuardDuty prior to being added as a member. When you use CreateMembers as an
        Organizations delegated administrator, GuardDuty applies your organization's auto-enable settings to the member
        accounts in this request, irrespective of the accounts being new or existing members. For more information about
        the existing auto-enable settings for your organization, see DescribeOrganizationConfiguration. If you
        disassociate a member account that was added by invitation, the member account details obtained from this API,
        including the associated email addresses, will be retained. This is done so that the delegated administrator can
        invoke the InviteMembers API without the need to invoke the CreateMembers API again. To remove the details
        associa

        Args:
            detector_id: The unique ID of the detector of the GuardDuty account for which you want to associate member
                accounts. To find the detectorId in the current Region, see the Settings page in the GuardDuty console,
                or run the ListDetectors API.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/detector/{DetectorId}/member"),
            path_params=[param[str]("DetectorId", detector_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DetectorMemberRequest | DetectorMemberRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateMembersResponse],
            error_mapper=create_members2_error_mapper,
            request_options=request_options,
        )

    async def delete_members2(
        self,
        detector_id: str,
        *,
        body: DetectorMemberDeleteRequest | DetectorMemberDeleteRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[DeleteMembersResponse, DeleteMembers2ErrorBody]:
        """Deletes GuardDuty member accounts (to the current GuardDuty administrator account) specified by the account
        IDs. With autoEnableOrganizationMembers configuration for your organization set to ALL, you'll receive an error
        if you attempt to disable GuardDuty for a member account in your organization.

        Args:
            detector_id: The unique ID of the detector of the GuardDuty account whose members you want to delete. To
                find the detectorId in the current Region, see the Settings page in the GuardDuty console, or run the
                ListDetectors API.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/detector/{DetectorId}/member/delete"),
            path_params=[param[str]("DetectorId", detector_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DetectorMemberDeleteRequest | DetectorMemberDeleteRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DeleteMembersResponse],
            error_mapper=delete_members2_error_mapper,
            request_options=request_options,
        )

    async def disassociate_members2(
        self,
        detector_id: str,
        *,
        body: DetectorMemberDisassociateRequest | DetectorMemberDisassociateRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[DisassociateMembersResponse, DisassociateMembers2ErrorBody]:
        """Disassociates GuardDuty member accounts (from the current administrator account) specified by the account
        IDs. When you disassociate an invited member from a GuardDuty delegated administrator, the member account
        details obtained from the CreateMembers API, including the associated email addresses, are retained. This is
        done so that the delegated administrator can invoke the InviteMembers API without the need to invoke the
        CreateMembers API again. To remove the details associated with a member account, the delegated administrator
        must invoke the DeleteMembers API. With autoEnableOrganizationMembers configuration for your organization set to
        ALL, you'll receive an error if you attempt to disassociate a member account before removing them from your
        organization. If you disassociate a member account that was added by invitation, the member account details
        obtained from this API, including the associated email addresses, will be retained. This is done so that the
        delegated administrator can invoke the InviteMembers API without the need to invoke the CreateMembers API again.
        To remove the details associated with a member account, the delegated administrator must invoke the
        DeleteMembers

        Args:
            detector_id: The unique ID of the detector of the GuardDuty account whose members you want to disassociate
                from the administrator account.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/detector/{DetectorId}/member/disassociate"),
            path_params=[param[str]("DetectorId", detector_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DetectorMemberDisassociateRequest | DetectorMemberDisassociateRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DisassociateMembersResponse],
            error_mapper=disassociate_members2_error_mapper,
            request_options=request_options,
        )

    async def get_member_detectors2(
        self,
        detector_id: str,
        *,
        body: DetectorMemberDetectorGetRequest | DetectorMemberDetectorGetRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetMemberDetectorsResponse, GetMemberDetectors2ErrorBody]:
        """Describes which data sources are enabled for the member account's detector. There might be regional
        differences because some data sources might not be available in all the Amazon Web Services Regions where
        GuardDuty is presently supported. For more information, see Regions and endpoints.

        Args:
            detector_id: The detector ID for the administrator account. To find the detectorId in the current Region,
                see the Settings page in the GuardDuty console, or run the ListDetectors API.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/detector/{DetectorId}/member/detector/get"),
            path_params=[param[str]("DetectorId", detector_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DetectorMemberDetectorGetRequest | DetectorMemberDetectorGetRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetMemberDetectorsResponse],
            error_mapper=get_member_detectors2_error_mapper,
            request_options=request_options,
        )

    async def get_members2(
        self,
        detector_id: str,
        *,
        body: DetectorMemberGetRequest | DetectorMemberGetRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetMembersResponse, GetMembers2ErrorBody]:
        """Retrieves GuardDuty member accounts (of the current GuardDuty administrator account) specified by the account
        IDs.

        Args:
            detector_id: The unique ID of the detector of the GuardDuty account whose members you want to retrieve. To
                find the detectorId in the current Region, see the Settings page in the GuardDuty console, or run the
                ListDetectors API.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/detector/{DetectorId}/member/get"),
            path_params=[param[str]("DetectorId", detector_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DetectorMemberGetRequest | DetectorMemberGetRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetMembersResponse],
            error_mapper=get_members2_error_mapper,
            request_options=request_options,
        )

    async def invite_members2(
        self,
        detector_id: str,
        *,
        body: DetectorMemberInviteRequest | DetectorMemberInviteRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[InviteMembersResponse, InviteMembers2ErrorBody]:
        """Invites Amazon Web Services accounts to become members of an organization administered by the Amazon Web
        Services account that invokes this API. If you are using Amazon Web Services Organizations to manage your
        GuardDuty environment, this step is not needed. For more information, see Managing accounts with organizations.
        To invite Amazon Web Services accounts, the first step is to ensure that GuardDuty has been enabled in the
        potential member accounts. You can now invoke this API to add accounts by invitation. The invited accounts can
        either accept or decline the invitation from their GuardDuty accounts. Each invited Amazon Web Services account
        can choose to accept the invitation from only one Amazon Web Services account. For more information, see
        Managing GuardDuty accounts by invitation. After the invite has been accepted and you choose to disassociate a
        member account (by using DisassociateMembers) from your account, the details of the member account obtained by
        invoking CreateMembers, including the associated email addresses, will be retained. This is done so that you can
        invoke InviteMembers without the need to invoke CreateMembers again. To remove the details associated with

        Args:
            detector_id: The unique ID of the detector of the GuardDuty account with which you want to invite members.
                To find the detectorId in the current Region, see the Settings page in the GuardDuty console, or run the
                ListDetectors API.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/detector/{DetectorId}/member/invite"),
            path_params=[param[str]("DetectorId", detector_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DetectorMemberInviteRequest | DetectorMemberInviteRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[InviteMembersResponse],
            error_mapper=invite_members2_error_mapper,
            request_options=request_options,
        )

    async def list_members2(
        self,
        detector_id: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        only_associated: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListMembersResponse, ListMembers2ErrorBody]:
        """Lists details about all member accounts for the current GuardDuty administrator account.

        Args:
            detector_id: The unique ID of the detector that is associated with the member. To find the detectorId in the
                current Region, see the Settings page in the GuardDuty console, or run the ListDetectors API.
            max_results: You can use this parameter to indicate the maximum number of items you want in the response.
                The default value is 50. The maximum value is 50.
            next_token: You can use this parameter when paginating results. Set the value of this parameter to null on
                your first call to the list action. For subsequent calls to the action, fill nextToken in the request
                with the value of NextToken from the previous response to continue listing data.
            only_associated: Specifies whether to only return associated members or to return all members (including
                members who haven't been invited yet or have been disassociated). Member accounts must have been
                previously associated with the GuardDuty administrator account using Create Members .
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/detector/{DetectorId}/member"),
            path_params=[param[str]("DetectorId", detector_id)],
            query_params=[
                param[int | None]("maxResults", max_results),
                param[str | None]("nextToken", next_token),
                param[str | None]("onlyAssociated", only_associated),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListMembersResponse],
            error_mapper=list_members2_error_mapper,
            request_options=request_options,
        )

    async def start_monitoring_members2(
        self,
        detector_id: str,
        *,
        body: DetectorMemberStartRequest | DetectorMemberStartRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[StartMonitoringMembersResponse, StartMonitoringMembers2ErrorBody]:
        """Turns on GuardDuty monitoring of the specified member accounts. Use this operation to restart monitoring of
        accounts that you stopped monitoring with the StopMonitoringMembers operation.

        Args:
            detector_id: The unique ID of the detector of the GuardDuty administrator account associated with the member
                accounts to monitor. To find the detectorId in the current Region, see the Settings page in the
                GuardDuty console, or run the ListDetectors API.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/detector/{DetectorId}/member/start"),
            path_params=[param[str]("DetectorId", detector_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DetectorMemberStartRequest | DetectorMemberStartRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[StartMonitoringMembersResponse],
            error_mapper=start_monitoring_members2_error_mapper,
            request_options=request_options,
        )

    async def stop_monitoring_members2(
        self,
        detector_id: str,
        *,
        body: DetectorMemberStopRequest | DetectorMemberStopRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[StopMonitoringMembersResponse, StopMonitoringMembers2ErrorBody]:
        """Stops GuardDuty monitoring for the specified member accounts. Use the StartMonitoringMembers operation to
        restart monitoring for those accounts. With autoEnableOrganizationMembers configuration for your organization
        set to ALL, you'll receive an error if you attempt to stop monitoring the member accounts in your organization.

        Args:
            detector_id: The unique ID of the detector associated with the GuardDuty administrator account that is
                monitoring member accounts. To find the detectorId in the current Region, see the Settings page in the
                GuardDuty console, or run the ListDetectors API.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/detector/{DetectorId}/member/stop"),
            path_params=[param[str]("DetectorId", detector_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DetectorMemberStopRequest | DetectorMemberStopRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[StopMonitoringMembersResponse],
            error_mapper=stop_monitoring_members2_error_mapper,
            request_options=request_options,
        )

    async def update_member_detectors2(
        self,
        detector_id: str,
        *,
        body: DetectorMemberDetectorUpdateRequest | DetectorMemberDetectorUpdateRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateMemberDetectorsResponse, UpdateMemberDetectors2ErrorBody]:
        """Contains information on member accounts to be updated. Specifying both EKS Runtime Monitoring
        (EKS_RUNTIME_MONITORING) and Runtime Monitoring (RUNTIME_MONITORING) will cause an error. You can add only one
        of these two features because Runtime Monitoring already includes the threat detection for Amazon EKS resources.
        For more information, see Runtime Monitoring. There might be regional differences because some data sources
        might not be available in all the Amazon Web Services Regions where GuardDuty is presently supported. For more
        information, see Regions and endpoints.

        Args:
            detector_id: The detector ID of the administrator account. To find the detectorId in the current Region, see
                the Settings page in the GuardDuty console, or run the ListDetectors API.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/detector/{DetectorId}/member/detector/update"),
            path_params=[param[str]("DetectorId", detector_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DetectorMemberDetectorUpdateRequest | DetectorMemberDetectorUpdateRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[UpdateMemberDetectorsResponse],
            error_mapper=update_member_detectors2_error_mapper,
            request_options=request_options,
        )
