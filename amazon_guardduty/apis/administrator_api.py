from __future__ import annotations

from typing import Any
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
from ..errors.accept_administrator_invitation_error import (
    AcceptAdministratorInvitationErrorBody,
    accept_administrator_invitation_error_mapper,
)
from ..errors.disassociate_from_administrator_account_error import (
    DisassociateFromAdministratorAccountErrorBody,
    disassociate_from_administrator_account_error_mapper,
)
from ..errors.get_administrator_account_error import (
    GetAdministratorAccountErrorBody,
    get_administrator_account_error_mapper,
)
from ..models.detector_administrator_request import DetectorAdministratorRequest, DetectorAdministratorRequestDict
from ..models.get_administrator_account_response import GetAdministratorAccountResponse
from ..server.server import Server


class AdministratorApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = AdministratorApiWithRawResponse(client, server, auth)

    def accept_administrator_invitation(
        self,
        detector_id: str,
        *,
        body: DetectorAdministratorRequest | DetectorAdministratorRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Accepts the invitation to be a member account and get monitored by a GuardDuty administrator account that
        sent the invitation.

        Args:
            detector_id: The unique ID of the detector of the GuardDuty member account.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException InternalServerErrorException ``error`` is ``BadRequestException |
                InternalServerErrorException | RawError``."""
        return unwrap(
            self._with_raw_response.accept_administrator_invitation(
                detector_id, body=body, request_options=request_options
            ),
        )

    def disassociate_from_administrator_account(
        self, detector_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Disassociates the current GuardDuty member account from its administrator account. When you disassociate an
        invited member from a GuardDuty delegated administrator, the member account details obtained from the
        CreateMembers API, including the associated email addresses, are retained. This is done so that the delegated
        administrator can invoke the InviteMembers API without the need to invoke the CreateMembers API again. To remove
        the details associated with a member account, the delegated administrator must invoke the DeleteMembers API.
        With autoEnableOrganizationMembers configuration for your organization set to ALL, you'll receive an error if
        you attempt to disable GuardDuty in a member account.

        Args:
            detector_id: The unique ID of the detector of the GuardDuty member account.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException InternalServerErrorException ``error`` is ``BadRequestException |
                InternalServerErrorException | RawError``."""
        return unwrap(
            self._with_raw_response.disassociate_from_administrator_account(
                detector_id, request_options=request_options
            ),
        )

    def get_administrator_account(
        self, detector_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetAdministratorAccountResponse:
        """Provides the details of the GuardDuty administrator account associated with the current GuardDuty member
        account. Based on the type of account that runs this API, the following list shows how the API behavior varies:
        When the GuardDuty administrator account runs this API, it will return success (HTTP 200) but no content. When a
        member account runs this API, it will return the details of the GuardDuty administrator account that is
        associated with this calling member account. When an individual account (not associated with an organization)
        runs this API, it will return success (HTTP 200) but no content.

        Args:
            detector_id: The unique ID of the detector of the GuardDuty member account.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException InternalServerErrorException ``error`` is ``BadRequestException |
                InternalServerErrorException | RawError``."""
        return unwrap(self._with_raw_response.get_administrator_account(detector_id, request_options=request_options))

    @property
    def with_raw_response(self) -> AdministratorApiWithRawResponse:
        return self._with_raw_response


class AsyncAdministratorApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncAdministratorApiWithRawResponse(client, server, auth)

    async def accept_administrator_invitation(
        self,
        detector_id: str,
        *,
        body: DetectorAdministratorRequest | DetectorAdministratorRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Accepts the invitation to be a member account and get monitored by a GuardDuty administrator account that
        sent the invitation.

        Args:
            detector_id: The unique ID of the detector of the GuardDuty member account.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException InternalServerErrorException ``error`` is ``BadRequestException |
                InternalServerErrorException | RawError``."""
        return unwrap(
            await self._with_raw_response.accept_administrator_invitation(
                detector_id, body=body, request_options=request_options
            ),
        )

    async def disassociate_from_administrator_account(
        self, detector_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Disassociates the current GuardDuty member account from its administrator account. When you disassociate an
        invited member from a GuardDuty delegated administrator, the member account details obtained from the
        CreateMembers API, including the associated email addresses, are retained. This is done so that the delegated
        administrator can invoke the InviteMembers API without the need to invoke the CreateMembers API again. To remove
        the details associated with a member account, the delegated administrator must invoke the DeleteMembers API.
        With autoEnableOrganizationMembers configuration for your organization set to ALL, you'll receive an error if
        you attempt to disable GuardDuty in a member account.

        Args:
            detector_id: The unique ID of the detector of the GuardDuty member account.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException InternalServerErrorException ``error`` is ``BadRequestException |
                InternalServerErrorException | RawError``."""
        return unwrap(
            await self._with_raw_response.disassociate_from_administrator_account(
                detector_id, request_options=request_options
            ),
        )

    async def get_administrator_account(
        self, detector_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetAdministratorAccountResponse:
        """Provides the details of the GuardDuty administrator account associated with the current GuardDuty member
        account. Based on the type of account that runs this API, the following list shows how the API behavior varies:
        When the GuardDuty administrator account runs this API, it will return success (HTTP 200) but no content. When a
        member account runs this API, it will return the details of the GuardDuty administrator account that is
        associated with this calling member account. When an individual account (not associated with an organization)
        runs this API, it will return success (HTTP 200) but no content.

        Args:
            detector_id: The unique ID of the detector of the GuardDuty member account.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException InternalServerErrorException ``error`` is ``BadRequestException |
                InternalServerErrorException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_administrator_account(detector_id, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncAdministratorApiWithRawResponse:
        return self._with_raw_response


class AdministratorApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def accept_administrator_invitation(
        self,
        detector_id: str,
        *,
        body: DetectorAdministratorRequest | DetectorAdministratorRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], AcceptAdministratorInvitationErrorBody]:
        """Accepts the invitation to be a member account and get monitored by a GuardDuty administrator account that
        sent the invitation.

        Args:
            detector_id: The unique ID of the detector of the GuardDuty member account.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/detector/{DetectorId}/administrator"),
            path_params=[param[str]("DetectorId", detector_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DetectorAdministratorRequest | DetectorAdministratorRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=accept_administrator_invitation_error_mapper,
            request_options=request_options,
        )

    def disassociate_from_administrator_account(
        self, detector_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DisassociateFromAdministratorAccountErrorBody]:
        """Disassociates the current GuardDuty member account from its administrator account. When you disassociate an
        invited member from a GuardDuty delegated administrator, the member account details obtained from the
        CreateMembers API, including the associated email addresses, are retained. This is done so that the delegated
        administrator can invoke the InviteMembers API without the need to invoke the CreateMembers API again. To remove
        the details associated with a member account, the delegated administrator must invoke the DeleteMembers API.
        With autoEnableOrganizationMembers configuration for your organization set to ALL, you'll receive an error if
        you attempt to disable GuardDuty in a member account.

        Args:
            detector_id: The unique ID of the detector of the GuardDuty member account.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/detector/{DetectorId}/administrator/disassociate"),
            path_params=[param[str]("DetectorId", detector_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=disassociate_from_administrator_account_error_mapper,
            request_options=request_options,
        )

    def get_administrator_account(
        self, detector_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetAdministratorAccountResponse, GetAdministratorAccountErrorBody]:
        """Provides the details of the GuardDuty administrator account associated with the current GuardDuty member
        account. Based on the type of account that runs this API, the following list shows how the API behavior varies:
        When the GuardDuty administrator account runs this API, it will return success (HTTP 200) but no content. When a
        member account runs this API, it will return the details of the GuardDuty administrator account that is
        associated with this calling member account. When an individual account (not associated with an organization)
        runs this API, it will return success (HTTP 200) but no content.

        Args:
            detector_id: The unique ID of the detector of the GuardDuty member account.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/detector/{DetectorId}/administrator"),
            path_params=[param[str]("DetectorId", detector_id)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetAdministratorAccountResponse],
            error_mapper=get_administrator_account_error_mapper,
            request_options=request_options,
        )


class AsyncAdministratorApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def accept_administrator_invitation(
        self,
        detector_id: str,
        *,
        body: DetectorAdministratorRequest | DetectorAdministratorRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], AcceptAdministratorInvitationErrorBody]:
        """Accepts the invitation to be a member account and get monitored by a GuardDuty administrator account that
        sent the invitation.

        Args:
            detector_id: The unique ID of the detector of the GuardDuty member account.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/detector/{DetectorId}/administrator"),
            path_params=[param[str]("DetectorId", detector_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DetectorAdministratorRequest | DetectorAdministratorRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=accept_administrator_invitation_error_mapper,
            request_options=request_options,
        )

    async def disassociate_from_administrator_account(
        self, detector_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DisassociateFromAdministratorAccountErrorBody]:
        """Disassociates the current GuardDuty member account from its administrator account. When you disassociate an
        invited member from a GuardDuty delegated administrator, the member account details obtained from the
        CreateMembers API, including the associated email addresses, are retained. This is done so that the delegated
        administrator can invoke the InviteMembers API without the need to invoke the CreateMembers API again. To remove
        the details associated with a member account, the delegated administrator must invoke the DeleteMembers API.
        With autoEnableOrganizationMembers configuration for your organization set to ALL, you'll receive an error if
        you attempt to disable GuardDuty in a member account.

        Args:
            detector_id: The unique ID of the detector of the GuardDuty member account.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/detector/{DetectorId}/administrator/disassociate"),
            path_params=[param[str]("DetectorId", detector_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=disassociate_from_administrator_account_error_mapper,
            request_options=request_options,
        )

    async def get_administrator_account(
        self, detector_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetAdministratorAccountResponse, GetAdministratorAccountErrorBody]:
        """Provides the details of the GuardDuty administrator account associated with the current GuardDuty member
        account. Based on the type of account that runs this API, the following list shows how the API behavior varies:
        When the GuardDuty administrator account runs this API, it will return success (HTTP 200) but no content. When a
        member account runs this API, it will return the details of the GuardDuty administrator account that is
        associated with this calling member account. When an individual account (not associated with an organization)
        runs this API, it will return success (HTTP 200) but no content.

        Args:
            detector_id: The unique ID of the detector of the GuardDuty member account.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/detector/{DetectorId}/administrator"),
            path_params=[param[str]("DetectorId", detector_id)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetAdministratorAccountResponse],
            error_mapper=get_administrator_account_error_mapper,
            request_options=request_options,
        )
