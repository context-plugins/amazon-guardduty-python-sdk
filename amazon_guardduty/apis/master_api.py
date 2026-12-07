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
from ..errors.accept_invitation2_error import AcceptInvitation2ErrorBody, accept_invitation2_error_mapper
from ..errors.disassociate_from_master_account2_error import (
    DisassociateFromMasterAccount2ErrorBody,
    disassociate_from_master_account2_error_mapper,
)
from ..errors.get_master_account2_error import GetMasterAccount2ErrorBody, get_master_account2_error_mapper
from ..models.detector_master_request import DetectorMasterRequest, DetectorMasterRequestDict
from ..models.get_master_account_response import GetMasterAccountResponse
from ..server.server import Server


class MasterApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = MasterApiWithRawResponse(client, server, auth)

    def accept_invitation2(
        self,
        detector_id: str,
        *,
        body: DetectorMasterRequest | DetectorMasterRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Accepts the invitation to be monitored by a GuardDuty administrator account.

        Args:
            detector_id: The unique ID of the detector of the GuardDuty member account. To find the detectorId in the
                current Region, see the Settings page in the GuardDuty console, or run the ListDetectors API.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException InternalServerErrorException ``error`` is ``BadRequestException |
                InternalServerErrorException | RawError``."""
        return unwrap(
            self._with_raw_response.accept_invitation2(detector_id, body=body, request_options=request_options)
        )

    def disassociate_from_master_account2(
        self, detector_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Disassociates the current GuardDuty member account from its administrator account. When you disassociate an
        invited member from a GuardDuty delegated administrator, the member account details obtained from the
        CreateMembers API, including the associated email addresses, are retained. This is done so that the delegated
        administrator can invoke the InviteMembers API without the need to invoke the CreateMembers API again. To remove
        the details associated with a member account, the delegated administrator must invoke the DeleteMembers API.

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
            self._with_raw_response.disassociate_from_master_account2(detector_id, request_options=request_options)
        )

    def get_master_account2(
        self, detector_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetMasterAccountResponse:
        """Provides the details for the GuardDuty administrator account associated with the current GuardDuty member
        account.

        Args:
            detector_id: The unique ID of the detector of the GuardDuty member account. To find the detectorId in the
                current Region, see the Settings page in the GuardDuty console, or run the ListDetectors API.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException InternalServerErrorException ``error`` is ``BadRequestException |
                InternalServerErrorException | RawError``."""
        return unwrap(self._with_raw_response.get_master_account2(detector_id, request_options=request_options))

    @property
    def with_raw_response(self) -> MasterApiWithRawResponse:
        return self._with_raw_response


class AsyncMasterApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncMasterApiWithRawResponse(client, server, auth)

    async def accept_invitation2(
        self,
        detector_id: str,
        *,
        body: DetectorMasterRequest | DetectorMasterRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Accepts the invitation to be monitored by a GuardDuty administrator account.

        Args:
            detector_id: The unique ID of the detector of the GuardDuty member account. To find the detectorId in the
                current Region, see the Settings page in the GuardDuty console, or run the ListDetectors API.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException InternalServerErrorException ``error`` is ``BadRequestException |
                InternalServerErrorException | RawError``."""
        return unwrap(
            await self._with_raw_response.accept_invitation2(detector_id, body=body, request_options=request_options)
        )

    async def disassociate_from_master_account2(
        self, detector_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Disassociates the current GuardDuty member account from its administrator account. When you disassociate an
        invited member from a GuardDuty delegated administrator, the member account details obtained from the
        CreateMembers API, including the associated email addresses, are retained. This is done so that the delegated
        administrator can invoke the InviteMembers API without the need to invoke the CreateMembers API again. To remove
        the details associated with a member account, the delegated administrator must invoke the DeleteMembers API.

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
            await self._with_raw_response.disassociate_from_master_account2(
                detector_id, request_options=request_options
            ),
        )

    async def get_master_account2(
        self, detector_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetMasterAccountResponse:
        """Provides the details for the GuardDuty administrator account associated with the current GuardDuty member
        account.

        Args:
            detector_id: The unique ID of the detector of the GuardDuty member account. To find the detectorId in the
                current Region, see the Settings page in the GuardDuty console, or run the ListDetectors API.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException InternalServerErrorException ``error`` is ``BadRequestException |
                InternalServerErrorException | RawError``."""
        return unwrap(await self._with_raw_response.get_master_account2(detector_id, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncMasterApiWithRawResponse:
        return self._with_raw_response


class MasterApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def accept_invitation2(
        self,
        detector_id: str,
        *,
        body: DetectorMasterRequest | DetectorMasterRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], AcceptInvitation2ErrorBody]:
        """Accepts the invitation to be monitored by a GuardDuty administrator account.

        Args:
            detector_id: The unique ID of the detector of the GuardDuty member account. To find the detectorId in the
                current Region, see the Settings page in the GuardDuty console, or run the ListDetectors API.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/detector/{DetectorId}/master"),
            path_params=[param[str]("DetectorId", detector_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DetectorMasterRequest | DetectorMasterRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=accept_invitation2_error_mapper,
            request_options=request_options,
        )

    def disassociate_from_master_account2(
        self, detector_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DisassociateFromMasterAccount2ErrorBody]:
        """Disassociates the current GuardDuty member account from its administrator account. When you disassociate an
        invited member from a GuardDuty delegated administrator, the member account details obtained from the
        CreateMembers API, including the associated email addresses, are retained. This is done so that the delegated
        administrator can invoke the InviteMembers API without the need to invoke the CreateMembers API again. To remove
        the details associated with a member account, the delegated administrator must invoke the DeleteMembers API.

        Args:
            detector_id: The unique ID of the detector of the GuardDuty member account.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/detector/{DetectorId}/master/disassociate"),
            path_params=[param[str]("DetectorId", detector_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=disassociate_from_master_account2_error_mapper,
            request_options=request_options,
        )

    def get_master_account2(
        self, detector_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetMasterAccountResponse, GetMasterAccount2ErrorBody]:
        """Provides the details for the GuardDuty administrator account associated with the current GuardDuty member
        account.

        Args:
            detector_id: The unique ID of the detector of the GuardDuty member account. To find the detectorId in the
                current Region, see the Settings page in the GuardDuty console, or run the ListDetectors API.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/detector/{DetectorId}/master"),
            path_params=[param[str]("DetectorId", detector_id)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetMasterAccountResponse],
            error_mapper=get_master_account2_error_mapper,
            request_options=request_options,
        )


class AsyncMasterApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def accept_invitation2(
        self,
        detector_id: str,
        *,
        body: DetectorMasterRequest | DetectorMasterRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], AcceptInvitation2ErrorBody]:
        """Accepts the invitation to be monitored by a GuardDuty administrator account.

        Args:
            detector_id: The unique ID of the detector of the GuardDuty member account. To find the detectorId in the
                current Region, see the Settings page in the GuardDuty console, or run the ListDetectors API.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/detector/{DetectorId}/master"),
            path_params=[param[str]("DetectorId", detector_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DetectorMasterRequest | DetectorMasterRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=accept_invitation2_error_mapper,
            request_options=request_options,
        )

    async def disassociate_from_master_account2(
        self, detector_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DisassociateFromMasterAccount2ErrorBody]:
        """Disassociates the current GuardDuty member account from its administrator account. When you disassociate an
        invited member from a GuardDuty delegated administrator, the member account details obtained from the
        CreateMembers API, including the associated email addresses, are retained. This is done so that the delegated
        administrator can invoke the InviteMembers API without the need to invoke the CreateMembers API again. To remove
        the details associated with a member account, the delegated administrator must invoke the DeleteMembers API.

        Args:
            detector_id: The unique ID of the detector of the GuardDuty member account.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/detector/{DetectorId}/master/disassociate"),
            path_params=[param[str]("DetectorId", detector_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=disassociate_from_master_account2_error_mapper,
            request_options=request_options,
        )

    async def get_master_account2(
        self, detector_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetMasterAccountResponse, GetMasterAccount2ErrorBody]:
        """Provides the details for the GuardDuty administrator account associated with the current GuardDuty member
        account.

        Args:
            detector_id: The unique ID of the detector of the GuardDuty member account. To find the detectorId in the
                current Region, see the Settings page in the GuardDuty console, or run the ListDetectors API.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/detector/{DetectorId}/master"),
            path_params=[param[str]("DetectorId", detector_id)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetMasterAccountResponse],
            error_mapper=get_master_account2_error_mapper,
            request_options=request_options,
        )
