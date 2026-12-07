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
from ..errors.create_trusted_entity_set_error import (
    CreateTrustedEntitySetErrorBody,
    create_trusted_entity_set_error_mapper,
)
from ..errors.delete_trusted_entity_set_error import (
    DeleteTrustedEntitySetErrorBody,
    delete_trusted_entity_set_error_mapper,
)
from ..errors.get_trusted_entity_set_error import GetTrustedEntitySetErrorBody, get_trusted_entity_set_error_mapper
from ..errors.list_trusted_entity_sets_error import (
    ListTrustedEntitySetsErrorBody,
    list_trusted_entity_sets_error_mapper,
)
from ..errors.update_trusted_entity_set_error import (
    UpdateTrustedEntitySetErrorBody,
    update_trusted_entity_set_error_mapper,
)
from ..models.create_trusted_entity_set_response import CreateTrustedEntitySetResponse
from ..models.detector_trustedentityset_request import (
    DetectorTrustedentitysetRequest,
    DetectorTrustedentitysetRequestDict,
)
from ..models.detector_trustedentityset_request_update_trusted_entity_set import (
    DetectorTrustedentitysetRequestUpdateTrustedEntitySet,
    DetectorTrustedentitysetRequestUpdateTrustedEntitySetDict,
)
from ..models.get_trusted_entity_set_response import GetTrustedEntitySetResponse
from ..models.list_trusted_entity_sets_response import ListTrustedEntitySetsResponse
from ..server.server import Server


class Trustedentityset:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = TrustedentitysetWithRawResponse(client, server, auth)

    def create_trusted_entity_set(
        self,
        detector_id: str,
        *,
        body: DetectorTrustedentitysetRequest | DetectorTrustedentitysetRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateTrustedEntitySetResponse:
        """Creates a new trusted entity set. In the trusted entity set, you can provide IP addresses and domains that
        you believe are secure for communication in your Amazon Web Services environment. GuardDuty will not generate
        findings for the entries that are specified in a trusted entity set. At any given time, you can have only one
        trusted entity set. Only users of the administrator account can manage the entity sets, which automatically
        apply to member accounts.

        Args:
            detector_id: The unique ID of the detector of the GuardDuty account for which you want to create a trusted
                entity set. To find the detectorId in the current Region, see the Settings page in the GuardDuty
                console, or run the ListDetectors API.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException InternalServerErrorException ``error`` is ``BadRequestException |
                InternalServerErrorException | RawError``."""
        return unwrap(
            self._with_raw_response.create_trusted_entity_set(detector_id, body=body, request_options=request_options)
        )

    def delete_trusted_entity_set(
        self, detector_id: str, trusted_entity_set_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Deletes the trusted entity set that is associated with the specified trustedEntitySetId.

        Args:
            detector_id: The unique ID of the detector associated with the trusted entity set resource. To find the
                detectorId in the current Region, see the Settings page in the GuardDuty console, or run the
                ListDetectors API.
            trusted_entity_set_id: The unique ID that helps GuardDuty identify which trusted entity set needs to be
                deleted.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException InternalServerErrorException ``error`` is ``BadRequestException |
                InternalServerErrorException | RawError``."""
        return unwrap(
            self._with_raw_response.delete_trusted_entity_set(
                detector_id, trusted_entity_set_id, request_options=request_options
            ),
        )

    def get_trusted_entity_set(
        self, detector_id: str, trusted_entity_set_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetTrustedEntitySetResponse:
        """Retrieves the trusted entity set associated with the specified trustedEntitySetId.

        Args:
            detector_id: The unique ID of the GuardDuty detector associated with this trusted entity set.
            trusted_entity_set_id: The unique ID that helps GuardDuty identify the trusted entity set.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException InternalServerErrorException ``error`` is ``BadRequestException |
                InternalServerErrorException | RawError``."""
        return unwrap(
            self._with_raw_response.get_trusted_entity_set(
                detector_id, trusted_entity_set_id, request_options=request_options
            ),
        )

    def list_trusted_entity_sets(
        self,
        detector_id: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListTrustedEntitySetsResponse:
        """Lists the trusted entity sets associated with the specified GuardDuty detector ID. If you use this operation
        from a member account, the trusted entity sets that are returned as a response, belong to the administrator
        account.

        Args:
            detector_id: The unique ID of the GuardDuty detector that is associated with this threat entity set. To find
                the detectorId in the current Region, see the Settings page in the GuardDuty console, or run the
                ListDetectors API.
            max_results: You can use this parameter to indicate the maximum number of items you want in the response.
                The default value is 50.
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
            self._with_raw_response.list_trusted_entity_sets(
                detector_id, max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    def update_trusted_entity_set(
        self,
        detector_id: str,
        trusted_entity_set_id: str,
        *,
        body: (
            DetectorTrustedentitysetRequestUpdateTrustedEntitySet
            | DetectorTrustedentitysetRequestUpdateTrustedEntitySetDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Updates the trusted entity set associated with the specified trustedEntitySetId.

        Args:
            detector_id: The unique ID of the GuardDuty detector associated with the threat entity set that you want to
                update. To find the detectorId in the current Region, see the Settings page in the GuardDuty console, or
                run the ListDetectors API.
            trusted_entity_set_id: The ID returned by GuardDuty after updating the trusted entity set resource.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException InternalServerErrorException ``error`` is ``BadRequestException |
                InternalServerErrorException | RawError``."""
        return unwrap(
            self._with_raw_response.update_trusted_entity_set(
                detector_id, trusted_entity_set_id, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> TrustedentitysetWithRawResponse:
        return self._with_raw_response


class AsyncTrustedentityset:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncTrustedentitysetWithRawResponse(client, server, auth)

    async def create_trusted_entity_set(
        self,
        detector_id: str,
        *,
        body: DetectorTrustedentitysetRequest | DetectorTrustedentitysetRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateTrustedEntitySetResponse:
        """Creates a new trusted entity set. In the trusted entity set, you can provide IP addresses and domains that
        you believe are secure for communication in your Amazon Web Services environment. GuardDuty will not generate
        findings for the entries that are specified in a trusted entity set. At any given time, you can have only one
        trusted entity set. Only users of the administrator account can manage the entity sets, which automatically
        apply to member accounts.

        Args:
            detector_id: The unique ID of the detector of the GuardDuty account for which you want to create a trusted
                entity set. To find the detectorId in the current Region, see the Settings page in the GuardDuty
                console, or run the ListDetectors API.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException InternalServerErrorException ``error`` is ``BadRequestException |
                InternalServerErrorException | RawError``."""
        return unwrap(
            await self._with_raw_response.create_trusted_entity_set(
                detector_id, body=body, request_options=request_options
            ),
        )

    async def delete_trusted_entity_set(
        self, detector_id: str, trusted_entity_set_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Deletes the trusted entity set that is associated with the specified trustedEntitySetId.

        Args:
            detector_id: The unique ID of the detector associated with the trusted entity set resource. To find the
                detectorId in the current Region, see the Settings page in the GuardDuty console, or run the
                ListDetectors API.
            trusted_entity_set_id: The unique ID that helps GuardDuty identify which trusted entity set needs to be
                deleted.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException InternalServerErrorException ``error`` is ``BadRequestException |
                InternalServerErrorException | RawError``."""
        return unwrap(
            await self._with_raw_response.delete_trusted_entity_set(
                detector_id, trusted_entity_set_id, request_options=request_options
            ),
        )

    async def get_trusted_entity_set(
        self, detector_id: str, trusted_entity_set_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetTrustedEntitySetResponse:
        """Retrieves the trusted entity set associated with the specified trustedEntitySetId.

        Args:
            detector_id: The unique ID of the GuardDuty detector associated with this trusted entity set.
            trusted_entity_set_id: The unique ID that helps GuardDuty identify the trusted entity set.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException InternalServerErrorException ``error`` is ``BadRequestException |
                InternalServerErrorException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_trusted_entity_set(
                detector_id, trusted_entity_set_id, request_options=request_options
            ),
        )

    async def list_trusted_entity_sets(
        self,
        detector_id: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListTrustedEntitySetsResponse:
        """Lists the trusted entity sets associated with the specified GuardDuty detector ID. If you use this operation
        from a member account, the trusted entity sets that are returned as a response, belong to the administrator
        account.

        Args:
            detector_id: The unique ID of the GuardDuty detector that is associated with this threat entity set. To find
                the detectorId in the current Region, see the Settings page in the GuardDuty console, or run the
                ListDetectors API.
            max_results: You can use this parameter to indicate the maximum number of items you want in the response.
                The default value is 50.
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
            await self._with_raw_response.list_trusted_entity_sets(
                detector_id, max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    async def update_trusted_entity_set(
        self,
        detector_id: str,
        trusted_entity_set_id: str,
        *,
        body: (
            DetectorTrustedentitysetRequestUpdateTrustedEntitySet
            | DetectorTrustedentitysetRequestUpdateTrustedEntitySetDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Updates the trusted entity set associated with the specified trustedEntitySetId.

        Args:
            detector_id: The unique ID of the GuardDuty detector associated with the threat entity set that you want to
                update. To find the detectorId in the current Region, see the Settings page in the GuardDuty console, or
                run the ListDetectors API.
            trusted_entity_set_id: The ID returned by GuardDuty after updating the trusted entity set resource.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException InternalServerErrorException ``error`` is ``BadRequestException |
                InternalServerErrorException | RawError``."""
        return unwrap(
            await self._with_raw_response.update_trusted_entity_set(
                detector_id, trusted_entity_set_id, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncTrustedentitysetWithRawResponse:
        return self._with_raw_response


class TrustedentitysetWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_trusted_entity_set(
        self,
        detector_id: str,
        *,
        body: DetectorTrustedentitysetRequest | DetectorTrustedentitysetRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateTrustedEntitySetResponse, CreateTrustedEntitySetErrorBody]:
        """Creates a new trusted entity set. In the trusted entity set, you can provide IP addresses and domains that
        you believe are secure for communication in your Amazon Web Services environment. GuardDuty will not generate
        findings for the entries that are specified in a trusted entity set. At any given time, you can have only one
        trusted entity set. Only users of the administrator account can manage the entity sets, which automatically
        apply to member accounts.

        Args:
            detector_id: The unique ID of the detector of the GuardDuty account for which you want to create a trusted
                entity set. To find the detectorId in the current Region, see the Settings page in the GuardDuty
                console, or run the ListDetectors API.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/detector/{DetectorId}/trustedentityset"),
            path_params=[param[str]("DetectorId", detector_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DetectorTrustedentitysetRequest | DetectorTrustedentitysetRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateTrustedEntitySetResponse],
            error_mapper=create_trusted_entity_set_error_mapper,
            request_options=request_options,
        )

    def delete_trusted_entity_set(
        self, detector_id: str, trusted_entity_set_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteTrustedEntitySetErrorBody]:
        """Deletes the trusted entity set that is associated with the specified trustedEntitySetId.

        Args:
            detector_id: The unique ID of the detector associated with the trusted entity set resource. To find the
                detectorId in the current Region, see the Settings page in the GuardDuty console, or run the
                ListDetectors API.
            trusted_entity_set_id: The unique ID that helps GuardDuty identify which trusted entity set needs to be
                deleted.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/detector/{DetectorId}/trustedentityset/{TrustedEntitySetId}"),
            path_params=[
                param[str]("DetectorId", detector_id),
                param[str]("TrustedEntitySetId", trusted_entity_set_id),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=delete_trusted_entity_set_error_mapper,
            request_options=request_options,
        )

    def get_trusted_entity_set(
        self, detector_id: str, trusted_entity_set_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetTrustedEntitySetResponse, GetTrustedEntitySetErrorBody]:
        """Retrieves the trusted entity set associated with the specified trustedEntitySetId.

        Args:
            detector_id: The unique ID of the GuardDuty detector associated with this trusted entity set.
            trusted_entity_set_id: The unique ID that helps GuardDuty identify the trusted entity set.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/detector/{DetectorId}/trustedentityset/{TrustedEntitySetId}"),
            path_params=[
                param[str]("DetectorId", detector_id),
                param[str]("TrustedEntitySetId", trusted_entity_set_id),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetTrustedEntitySetResponse],
            error_mapper=get_trusted_entity_set_error_mapper,
            request_options=request_options,
        )

    def list_trusted_entity_sets(
        self,
        detector_id: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListTrustedEntitySetsResponse, ListTrustedEntitySetsErrorBody]:
        """Lists the trusted entity sets associated with the specified GuardDuty detector ID. If you use this operation
        from a member account, the trusted entity sets that are returned as a response, belong to the administrator
        account.

        Args:
            detector_id: The unique ID of the GuardDuty detector that is associated with this threat entity set. To find
                the detectorId in the current Region, see the Settings page in the GuardDuty console, or run the
                ListDetectors API.
            max_results: You can use this parameter to indicate the maximum number of items you want in the response.
                The default value is 50.
            next_token: You can use this parameter when paginating results. Set the value of this parameter to null on
                your first call to the list action. For subsequent calls to the action, fill nextToken in the request
                with the value of NextToken from the previous response to continue listing data.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/detector/{DetectorId}/trustedentityset"),
            path_params=[param[str]("DetectorId", detector_id)],
            query_params=[param[int | None]("maxResults", max_results), param[str | None]("nextToken", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListTrustedEntitySetsResponse],
            error_mapper=list_trusted_entity_sets_error_mapper,
            request_options=request_options,
        )

    def update_trusted_entity_set(
        self,
        detector_id: str,
        trusted_entity_set_id: str,
        *,
        body: (
            DetectorTrustedentitysetRequestUpdateTrustedEntitySet
            | DetectorTrustedentitysetRequestUpdateTrustedEntitySetDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UpdateTrustedEntitySetErrorBody]:
        """Updates the trusted entity set associated with the specified trustedEntitySetId.

        Args:
            detector_id: The unique ID of the GuardDuty detector associated with the threat entity set that you want to
                update. To find the detectorId in the current Region, see the Settings page in the GuardDuty console, or
                run the ListDetectors API.
            trusted_entity_set_id: The ID returned by GuardDuty after updating the trusted entity set resource.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/detector/{DetectorId}/trustedentityset/{TrustedEntitySetId}"),
            path_params=[
                param[str]("DetectorId", detector_id),
                param[str]("TrustedEntitySetId", trusted_entity_set_id),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    DetectorTrustedentitysetRequestUpdateTrustedEntitySet
                    | DetectorTrustedentitysetRequestUpdateTrustedEntitySetDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=update_trusted_entity_set_error_mapper,
            request_options=request_options,
        )


class AsyncTrustedentitysetWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_trusted_entity_set(
        self,
        detector_id: str,
        *,
        body: DetectorTrustedentitysetRequest | DetectorTrustedentitysetRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateTrustedEntitySetResponse, CreateTrustedEntitySetErrorBody]:
        """Creates a new trusted entity set. In the trusted entity set, you can provide IP addresses and domains that
        you believe are secure for communication in your Amazon Web Services environment. GuardDuty will not generate
        findings for the entries that are specified in a trusted entity set. At any given time, you can have only one
        trusted entity set. Only users of the administrator account can manage the entity sets, which automatically
        apply to member accounts.

        Args:
            detector_id: The unique ID of the detector of the GuardDuty account for which you want to create a trusted
                entity set. To find the detectorId in the current Region, see the Settings page in the GuardDuty
                console, or run the ListDetectors API.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/detector/{DetectorId}/trustedentityset"),
            path_params=[param[str]("DetectorId", detector_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DetectorTrustedentitysetRequest | DetectorTrustedentitysetRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateTrustedEntitySetResponse],
            error_mapper=create_trusted_entity_set_error_mapper,
            request_options=request_options,
        )

    async def delete_trusted_entity_set(
        self, detector_id: str, trusted_entity_set_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteTrustedEntitySetErrorBody]:
        """Deletes the trusted entity set that is associated with the specified trustedEntitySetId.

        Args:
            detector_id: The unique ID of the detector associated with the trusted entity set resource. To find the
                detectorId in the current Region, see the Settings page in the GuardDuty console, or run the
                ListDetectors API.
            trusted_entity_set_id: The unique ID that helps GuardDuty identify which trusted entity set needs to be
                deleted.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/detector/{DetectorId}/trustedentityset/{TrustedEntitySetId}"),
            path_params=[
                param[str]("DetectorId", detector_id),
                param[str]("TrustedEntitySetId", trusted_entity_set_id),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=delete_trusted_entity_set_error_mapper,
            request_options=request_options,
        )

    async def get_trusted_entity_set(
        self, detector_id: str, trusted_entity_set_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetTrustedEntitySetResponse, GetTrustedEntitySetErrorBody]:
        """Retrieves the trusted entity set associated with the specified trustedEntitySetId.

        Args:
            detector_id: The unique ID of the GuardDuty detector associated with this trusted entity set.
            trusted_entity_set_id: The unique ID that helps GuardDuty identify the trusted entity set.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/detector/{DetectorId}/trustedentityset/{TrustedEntitySetId}"),
            path_params=[
                param[str]("DetectorId", detector_id),
                param[str]("TrustedEntitySetId", trusted_entity_set_id),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetTrustedEntitySetResponse],
            error_mapper=get_trusted_entity_set_error_mapper,
            request_options=request_options,
        )

    async def list_trusted_entity_sets(
        self,
        detector_id: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListTrustedEntitySetsResponse, ListTrustedEntitySetsErrorBody]:
        """Lists the trusted entity sets associated with the specified GuardDuty detector ID. If you use this operation
        from a member account, the trusted entity sets that are returned as a response, belong to the administrator
        account.

        Args:
            detector_id: The unique ID of the GuardDuty detector that is associated with this threat entity set. To find
                the detectorId in the current Region, see the Settings page in the GuardDuty console, or run the
                ListDetectors API.
            max_results: You can use this parameter to indicate the maximum number of items you want in the response.
                The default value is 50.
            next_token: You can use this parameter when paginating results. Set the value of this parameter to null on
                your first call to the list action. For subsequent calls to the action, fill nextToken in the request
                with the value of NextToken from the previous response to continue listing data.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/detector/{DetectorId}/trustedentityset"),
            path_params=[param[str]("DetectorId", detector_id)],
            query_params=[param[int | None]("maxResults", max_results), param[str | None]("nextToken", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListTrustedEntitySetsResponse],
            error_mapper=list_trusted_entity_sets_error_mapper,
            request_options=request_options,
        )

    async def update_trusted_entity_set(
        self,
        detector_id: str,
        trusted_entity_set_id: str,
        *,
        body: (
            DetectorTrustedentitysetRequestUpdateTrustedEntitySet
            | DetectorTrustedentitysetRequestUpdateTrustedEntitySetDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UpdateTrustedEntitySetErrorBody]:
        """Updates the trusted entity set associated with the specified trustedEntitySetId.

        Args:
            detector_id: The unique ID of the GuardDuty detector associated with the threat entity set that you want to
                update. To find the detectorId in the current Region, see the Settings page in the GuardDuty console, or
                run the ListDetectors API.
            trusted_entity_set_id: The ID returned by GuardDuty after updating the trusted entity set resource.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/detector/{DetectorId}/trustedentityset/{TrustedEntitySetId}"),
            path_params=[
                param[str]("DetectorId", detector_id),
                param[str]("TrustedEntitySetId", trusted_entity_set_id),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    DetectorTrustedentitysetRequestUpdateTrustedEntitySet
                    | DetectorTrustedentitysetRequestUpdateTrustedEntitySetDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=update_trusted_entity_set_error_mapper,
            request_options=request_options,
        )
