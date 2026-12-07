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
from ..errors.decline_invitations_error import DeclineInvitationsErrorBody, decline_invitations_error_mapper
from ..errors.delete_invitations_error import DeleteInvitationsErrorBody, delete_invitations_error_mapper
from ..errors.get_invitations_count_error import GetInvitationsCountErrorBody, get_invitations_count_error_mapper
from ..errors.list_invitations_error import ListInvitationsErrorBody, list_invitations_error_mapper
from ..models.decline_invitations_response import DeclineInvitationsResponse
from ..models.delete_invitations_response import DeleteInvitationsResponse
from ..models.get_invitations_count_response import GetInvitationsCountResponse
from ..models.invitation_decline_request import InvitationDeclineRequest, InvitationDeclineRequestDict
from ..models.invitation_delete_request import InvitationDeleteRequest, InvitationDeleteRequestDict
from ..models.list_invitations_response import ListInvitationsResponse
from ..server.server import Server


class InvitationApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = InvitationApiWithRawResponse(client, server, auth)

    def decline_invitations(
        self,
        *,
        body: InvitationDeclineRequest | InvitationDeclineRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> DeclineInvitationsResponse:
        """Declines invitations sent to the current member account by Amazon Web Services accounts specified by their
        account IDs.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException InternalServerErrorException ``error`` is ``BadRequestException |
                InternalServerErrorException | RawError``."""
        return unwrap(self._with_raw_response.decline_invitations(body=body, request_options=request_options))

    def delete_invitations(
        self,
        *,
        body: InvitationDeleteRequest | InvitationDeleteRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> DeleteInvitationsResponse:
        """Deletes invitations sent to the current member account by Amazon Web Services accounts specified by their
        account IDs.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException InternalServerErrorException ``error`` is ``BadRequestException |
                InternalServerErrorException | RawError``."""
        return unwrap(self._with_raw_response.delete_invitations(body=body, request_options=request_options))

    def get_invitations_count(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetInvitationsCountResponse:
        """Returns the count of all GuardDuty membership invitations that were sent to the current member account except
        the currently accepted invitation.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException InternalServerErrorException ``error`` is ``BadRequestException |
                InternalServerErrorException | RawError``."""
        return unwrap(self._with_raw_response.get_invitations_count(request_options=request_options))

    def list_invitations(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListInvitationsResponse:
        """Lists all GuardDuty membership invitations that were sent to the current Amazon Web Services account.

        Args:
            max_results: You can use this parameter to indicate the maximum number of items that you want in the
                response. The default value is 50. The maximum value is 50.
            next_token: You can use this parameter when paginating results. Set the value of this parameter to null on
                your first call to the list action. For subsequent calls to the action, fill nextToken in the request
                with the value of NextToken from the previous response to continue listing data.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException InternalServerErrorException ``error`` is ``BadRequestException |
                InternalServerErrorException | RawError``."""
        return unwrap(
            self._with_raw_response.list_invitations(
                max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> InvitationApiWithRawResponse:
        return self._with_raw_response


class AsyncInvitationApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncInvitationApiWithRawResponse(client, server, auth)

    async def decline_invitations(
        self,
        *,
        body: InvitationDeclineRequest | InvitationDeclineRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> DeclineInvitationsResponse:
        """Declines invitations sent to the current member account by Amazon Web Services accounts specified by their
        account IDs.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException InternalServerErrorException ``error`` is ``BadRequestException |
                InternalServerErrorException | RawError``."""
        return unwrap(await self._with_raw_response.decline_invitations(body=body, request_options=request_options))

    async def delete_invitations(
        self,
        *,
        body: InvitationDeleteRequest | InvitationDeleteRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> DeleteInvitationsResponse:
        """Deletes invitations sent to the current member account by Amazon Web Services accounts specified by their
        account IDs.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException InternalServerErrorException ``error`` is ``BadRequestException |
                InternalServerErrorException | RawError``."""
        return unwrap(await self._with_raw_response.delete_invitations(body=body, request_options=request_options))

    async def get_invitations_count(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetInvitationsCountResponse:
        """Returns the count of all GuardDuty membership invitations that were sent to the current member account except
        the currently accepted invitation.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException InternalServerErrorException ``error`` is ``BadRequestException |
                InternalServerErrorException | RawError``."""
        return unwrap(await self._with_raw_response.get_invitations_count(request_options=request_options))

    async def list_invitations(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListInvitationsResponse:
        """Lists all GuardDuty membership invitations that were sent to the current Amazon Web Services account.

        Args:
            max_results: You can use this parameter to indicate the maximum number of items that you want in the
                response. The default value is 50. The maximum value is 50.
            next_token: You can use this parameter when paginating results. Set the value of this parameter to null on
                your first call to the list action. For subsequent calls to the action, fill nextToken in the request
                with the value of NextToken from the previous response to continue listing data.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException InternalServerErrorException ``error`` is ``BadRequestException |
                InternalServerErrorException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_invitations(
                max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncInvitationApiWithRawResponse:
        return self._with_raw_response


class InvitationApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def decline_invitations(
        self,
        *,
        body: InvitationDeclineRequest | InvitationDeclineRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[DeclineInvitationsResponse, DeclineInvitationsErrorBody]:
        """Declines invitations sent to the current member account by Amazon Web Services accounts specified by their
        account IDs.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/invitation/decline"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[InvitationDeclineRequest | InvitationDeclineRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DeclineInvitationsResponse],
            error_mapper=decline_invitations_error_mapper,
            request_options=request_options,
        )

    def delete_invitations(
        self,
        *,
        body: InvitationDeleteRequest | InvitationDeleteRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[DeleteInvitationsResponse, DeleteInvitationsErrorBody]:
        """Deletes invitations sent to the current member account by Amazon Web Services accounts specified by their
        account IDs.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/invitation/delete"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[InvitationDeleteRequest | InvitationDeleteRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DeleteInvitationsResponse],
            error_mapper=delete_invitations_error_mapper,
            request_options=request_options,
        )

    def get_invitations_count(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetInvitationsCountResponse, GetInvitationsCountErrorBody]:
        """Returns the count of all GuardDuty membership invitations that were sent to the current member account except
        the currently accepted invitation.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/invitation/count"),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetInvitationsCountResponse],
            error_mapper=get_invitations_count_error_mapper,
            request_options=request_options,
        )

    def list_invitations(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListInvitationsResponse, ListInvitationsErrorBody]:
        """Lists all GuardDuty membership invitations that were sent to the current Amazon Web Services account.

        Args:
            max_results: You can use this parameter to indicate the maximum number of items that you want in the
                response. The default value is 50. The maximum value is 50.
            next_token: You can use this parameter when paginating results. Set the value of this parameter to null on
                your first call to the list action. For subsequent calls to the action, fill nextToken in the request
                with the value of NextToken from the previous response to continue listing data.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/invitation"),
            query_params=[param[int | None]("maxResults", max_results), param[str | None]("nextToken", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListInvitationsResponse],
            error_mapper=list_invitations_error_mapper,
            request_options=request_options,
        )


class AsyncInvitationApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def decline_invitations(
        self,
        *,
        body: InvitationDeclineRequest | InvitationDeclineRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[DeclineInvitationsResponse, DeclineInvitationsErrorBody]:
        """Declines invitations sent to the current member account by Amazon Web Services accounts specified by their
        account IDs.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/invitation/decline"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[InvitationDeclineRequest | InvitationDeclineRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DeclineInvitationsResponse],
            error_mapper=decline_invitations_error_mapper,
            request_options=request_options,
        )

    async def delete_invitations(
        self,
        *,
        body: InvitationDeleteRequest | InvitationDeleteRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[DeleteInvitationsResponse, DeleteInvitationsErrorBody]:
        """Deletes invitations sent to the current member account by Amazon Web Services accounts specified by their
        account IDs.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/invitation/delete"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[InvitationDeleteRequest | InvitationDeleteRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DeleteInvitationsResponse],
            error_mapper=delete_invitations_error_mapper,
            request_options=request_options,
        )

    async def get_invitations_count(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetInvitationsCountResponse, GetInvitationsCountErrorBody]:
        """Returns the count of all GuardDuty membership invitations that were sent to the current member account except
        the currently accepted invitation.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/invitation/count"),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetInvitationsCountResponse],
            error_mapper=get_invitations_count_error_mapper,
            request_options=request_options,
        )

    async def list_invitations(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListInvitationsResponse, ListInvitationsErrorBody]:
        """Lists all GuardDuty membership invitations that were sent to the current Amazon Web Services account.

        Args:
            max_results: You can use this parameter to indicate the maximum number of items that you want in the
                response. The default value is 50. The maximum value is 50.
            next_token: You can use this parameter when paginating results. Set the value of this parameter to null on
                your first call to the list action. For subsequent calls to the action, fill nextToken in the request
                with the value of NextToken from the previous response to continue listing data.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/invitation"),
            query_params=[param[int | None]("maxResults", max_results), param[str | None]("nextToken", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListInvitationsResponse],
            error_mapper=list_invitations_error_mapper,
            request_options=request_options,
        )
