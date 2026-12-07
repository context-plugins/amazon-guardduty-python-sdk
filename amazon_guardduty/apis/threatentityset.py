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
from ..errors.create_threat_entity_set_error import (
    CreateThreatEntitySetErrorBody,
    create_threat_entity_set_error_mapper,
)
from ..errors.delete_threat_entity_set_error import (
    DeleteThreatEntitySetErrorBody,
    delete_threat_entity_set_error_mapper,
)
from ..errors.get_threat_entity_set_error import GetThreatEntitySetErrorBody, get_threat_entity_set_error_mapper
from ..errors.list_threat_entity_sets_error import ListThreatEntitySetsErrorBody, list_threat_entity_sets_error_mapper
from ..errors.update_threat_entity_set_error import (
    UpdateThreatEntitySetErrorBody,
    update_threat_entity_set_error_mapper,
)
from ..models.create_threat_entity_set_response import CreateThreatEntitySetResponse
from ..models.detector_threatentityset_request import DetectorThreatentitysetRequest, DetectorThreatentitysetRequestDict
from ..models.detector_threatentityset_request_update_threat_entity_set import (
    DetectorThreatentitysetRequestUpdateThreatEntitySet,
    DetectorThreatentitysetRequestUpdateThreatEntitySetDict,
)
from ..models.get_threat_entity_set_response import GetThreatEntitySetResponse
from ..models.list_threat_entity_sets_response import ListThreatEntitySetsResponse
from ..server.server import Server


class Threatentityset:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = ThreatentitysetWithRawResponse(client, server, auth)

    def create_threat_entity_set(
        self,
        detector_id: str,
        *,
        body: DetectorThreatentitysetRequest | DetectorThreatentitysetRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateThreatEntitySetResponse:
        """Creates a new threat entity set. In a threat entity set, you can provide known malicious threat entities for
        your Amazon Web Services environment. GuardDuty generates findings based on the entries in the threat entity
        sets. Only users of the administrator account can manage entity sets, which automatically apply to member
        accounts.

        Args:
            detector_id: The unique ID of the detector of the GuardDuty account for which you want to create a threat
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
            self._with_raw_response.create_threat_entity_set(detector_id, body=body, request_options=request_options)
        )

    def delete_threat_entity_set(
        self, detector_id: str, threat_entity_set_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Deletes the threat entity set that is associated with the specified threatEntitySetId.

        Args:
            detector_id: The unique ID of the detector associated with the threat entity set resource. To find the
                detectorId in the current Region, see the Settings page in the GuardDuty console, or run the
                ListDetectors API.
            threat_entity_set_id: The unique ID that helps GuardDuty identify which threat entity set needs to be
                deleted.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException InternalServerErrorException ``error`` is ``BadRequestException |
                InternalServerErrorException | RawError``."""
        return unwrap(
            self._with_raw_response.delete_threat_entity_set(
                detector_id, threat_entity_set_id, request_options=request_options
            ),
        )

    def get_threat_entity_set(
        self, detector_id: str, threat_entity_set_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetThreatEntitySetResponse:
        """Retrieves the threat entity set associated with the specified threatEntitySetId.

        Args:
            detector_id: The unique ID of the detector associated with the threat entity set resource. To find the
                detectorId in the current Region, see the Settings page in the GuardDuty console, or run the
                ListDetectors API.
            threat_entity_set_id: The unique ID that helps GuardDuty identify the threat entity set.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException InternalServerErrorException ``error`` is ``BadRequestException |
                InternalServerErrorException | RawError``."""
        return unwrap(
            self._with_raw_response.get_threat_entity_set(
                detector_id, threat_entity_set_id, request_options=request_options
            ),
        )

    def list_threat_entity_sets(
        self,
        detector_id: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListThreatEntitySetsResponse:
        """Lists the threat entity sets associated with the specified GuardDuty detector ID. If you use this operation
        from a member account, the threat entity sets that are returned as a response, belong to the administrator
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
            self._with_raw_response.list_threat_entity_sets(
                detector_id, max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    def update_threat_entity_set(
        self,
        detector_id: str,
        threat_entity_set_id: str,
        *,
        body: (
            DetectorThreatentitysetRequestUpdateThreatEntitySet
            | DetectorThreatentitysetRequestUpdateThreatEntitySetDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Updates the threat entity set associated with the specified threatEntitySetId.

        Args:
            detector_id: The unique ID of the GuardDuty detector associated with the threat entity set that you want to
                update. To find the detectorId in the current Region, see the Settings page in the GuardDuty console, or
                run the ListDetectors API.
            threat_entity_set_id: The ID returned by GuardDuty after updating the threat entity set resource.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException InternalServerErrorException ``error`` is ``BadRequestException |
                InternalServerErrorException | RawError``."""
        return unwrap(
            self._with_raw_response.update_threat_entity_set(
                detector_id, threat_entity_set_id, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> ThreatentitysetWithRawResponse:
        return self._with_raw_response


class AsyncThreatentityset:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncThreatentitysetWithRawResponse(client, server, auth)

    async def create_threat_entity_set(
        self,
        detector_id: str,
        *,
        body: DetectorThreatentitysetRequest | DetectorThreatentitysetRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateThreatEntitySetResponse:
        """Creates a new threat entity set. In a threat entity set, you can provide known malicious threat entities for
        your Amazon Web Services environment. GuardDuty generates findings based on the entries in the threat entity
        sets. Only users of the administrator account can manage entity sets, which automatically apply to member
        accounts.

        Args:
            detector_id: The unique ID of the detector of the GuardDuty account for which you want to create a threat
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
            await self._with_raw_response.create_threat_entity_set(
                detector_id, body=body, request_options=request_options
            ),
        )

    async def delete_threat_entity_set(
        self, detector_id: str, threat_entity_set_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Deletes the threat entity set that is associated with the specified threatEntitySetId.

        Args:
            detector_id: The unique ID of the detector associated with the threat entity set resource. To find the
                detectorId in the current Region, see the Settings page in the GuardDuty console, or run the
                ListDetectors API.
            threat_entity_set_id: The unique ID that helps GuardDuty identify which threat entity set needs to be
                deleted.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException InternalServerErrorException ``error`` is ``BadRequestException |
                InternalServerErrorException | RawError``."""
        return unwrap(
            await self._with_raw_response.delete_threat_entity_set(
                detector_id, threat_entity_set_id, request_options=request_options
            ),
        )

    async def get_threat_entity_set(
        self, detector_id: str, threat_entity_set_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetThreatEntitySetResponse:
        """Retrieves the threat entity set associated with the specified threatEntitySetId.

        Args:
            detector_id: The unique ID of the detector associated with the threat entity set resource. To find the
                detectorId in the current Region, see the Settings page in the GuardDuty console, or run the
                ListDetectors API.
            threat_entity_set_id: The unique ID that helps GuardDuty identify the threat entity set.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException InternalServerErrorException ``error`` is ``BadRequestException |
                InternalServerErrorException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_threat_entity_set(
                detector_id, threat_entity_set_id, request_options=request_options
            ),
        )

    async def list_threat_entity_sets(
        self,
        detector_id: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListThreatEntitySetsResponse:
        """Lists the threat entity sets associated with the specified GuardDuty detector ID. If you use this operation
        from a member account, the threat entity sets that are returned as a response, belong to the administrator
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
            await self._with_raw_response.list_threat_entity_sets(
                detector_id, max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    async def update_threat_entity_set(
        self,
        detector_id: str,
        threat_entity_set_id: str,
        *,
        body: (
            DetectorThreatentitysetRequestUpdateThreatEntitySet
            | DetectorThreatentitysetRequestUpdateThreatEntitySetDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Updates the threat entity set associated with the specified threatEntitySetId.

        Args:
            detector_id: The unique ID of the GuardDuty detector associated with the threat entity set that you want to
                update. To find the detectorId in the current Region, see the Settings page in the GuardDuty console, or
                run the ListDetectors API.
            threat_entity_set_id: The ID returned by GuardDuty after updating the threat entity set resource.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException InternalServerErrorException ``error`` is ``BadRequestException |
                InternalServerErrorException | RawError``."""
        return unwrap(
            await self._with_raw_response.update_threat_entity_set(
                detector_id, threat_entity_set_id, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncThreatentitysetWithRawResponse:
        return self._with_raw_response


class ThreatentitysetWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_threat_entity_set(
        self,
        detector_id: str,
        *,
        body: DetectorThreatentitysetRequest | DetectorThreatentitysetRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateThreatEntitySetResponse, CreateThreatEntitySetErrorBody]:
        """Creates a new threat entity set. In a threat entity set, you can provide known malicious threat entities for
        your Amazon Web Services environment. GuardDuty generates findings based on the entries in the threat entity
        sets. Only users of the administrator account can manage entity sets, which automatically apply to member
        accounts.

        Args:
            detector_id: The unique ID of the detector of the GuardDuty account for which you want to create a threat
                entity set. To find the detectorId in the current Region, see the Settings page in the GuardDuty
                console, or run the ListDetectors API.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/detector/{DetectorId}/threatentityset"),
            path_params=[param[str]("DetectorId", detector_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DetectorThreatentitysetRequest | DetectorThreatentitysetRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateThreatEntitySetResponse],
            error_mapper=create_threat_entity_set_error_mapper,
            request_options=request_options,
        )

    def delete_threat_entity_set(
        self, detector_id: str, threat_entity_set_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteThreatEntitySetErrorBody]:
        """Deletes the threat entity set that is associated with the specified threatEntitySetId.

        Args:
            detector_id: The unique ID of the detector associated with the threat entity set resource. To find the
                detectorId in the current Region, see the Settings page in the GuardDuty console, or run the
                ListDetectors API.
            threat_entity_set_id: The unique ID that helps GuardDuty identify which threat entity set needs to be
                deleted.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/detector/{DetectorId}/threatentityset/{ThreatEntitySetId}"),
            path_params=[param[str]("DetectorId", detector_id), param[str]("ThreatEntitySetId", threat_entity_set_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=delete_threat_entity_set_error_mapper,
            request_options=request_options,
        )

    def get_threat_entity_set(
        self, detector_id: str, threat_entity_set_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetThreatEntitySetResponse, GetThreatEntitySetErrorBody]:
        """Retrieves the threat entity set associated with the specified threatEntitySetId.

        Args:
            detector_id: The unique ID of the detector associated with the threat entity set resource. To find the
                detectorId in the current Region, see the Settings page in the GuardDuty console, or run the
                ListDetectors API.
            threat_entity_set_id: The unique ID that helps GuardDuty identify the threat entity set.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/detector/{DetectorId}/threatentityset/{ThreatEntitySetId}"),
            path_params=[param[str]("DetectorId", detector_id), param[str]("ThreatEntitySetId", threat_entity_set_id)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetThreatEntitySetResponse],
            error_mapper=get_threat_entity_set_error_mapper,
            request_options=request_options,
        )

    def list_threat_entity_sets(
        self,
        detector_id: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListThreatEntitySetsResponse, ListThreatEntitySetsErrorBody]:
        """Lists the threat entity sets associated with the specified GuardDuty detector ID. If you use this operation
        from a member account, the threat entity sets that are returned as a response, belong to the administrator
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
            url_template=self._server.default("/detector/{DetectorId}/threatentityset"),
            path_params=[param[str]("DetectorId", detector_id)],
            query_params=[param[int | None]("maxResults", max_results), param[str | None]("nextToken", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListThreatEntitySetsResponse],
            error_mapper=list_threat_entity_sets_error_mapper,
            request_options=request_options,
        )

    def update_threat_entity_set(
        self,
        detector_id: str,
        threat_entity_set_id: str,
        *,
        body: (
            DetectorThreatentitysetRequestUpdateThreatEntitySet
            | DetectorThreatentitysetRequestUpdateThreatEntitySetDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UpdateThreatEntitySetErrorBody]:
        """Updates the threat entity set associated with the specified threatEntitySetId.

        Args:
            detector_id: The unique ID of the GuardDuty detector associated with the threat entity set that you want to
                update. To find the detectorId in the current Region, see the Settings page in the GuardDuty console, or
                run the ListDetectors API.
            threat_entity_set_id: The ID returned by GuardDuty after updating the threat entity set resource.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/detector/{DetectorId}/threatentityset/{ThreatEntitySetId}"),
            path_params=[param[str]("DetectorId", detector_id), param[str]("ThreatEntitySetId", threat_entity_set_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    DetectorThreatentitysetRequestUpdateThreatEntitySet
                    | DetectorThreatentitysetRequestUpdateThreatEntitySetDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=update_threat_entity_set_error_mapper,
            request_options=request_options,
        )


class AsyncThreatentitysetWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_threat_entity_set(
        self,
        detector_id: str,
        *,
        body: DetectorThreatentitysetRequest | DetectorThreatentitysetRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateThreatEntitySetResponse, CreateThreatEntitySetErrorBody]:
        """Creates a new threat entity set. In a threat entity set, you can provide known malicious threat entities for
        your Amazon Web Services environment. GuardDuty generates findings based on the entries in the threat entity
        sets. Only users of the administrator account can manage entity sets, which automatically apply to member
        accounts.

        Args:
            detector_id: The unique ID of the detector of the GuardDuty account for which you want to create a threat
                entity set. To find the detectorId in the current Region, see the Settings page in the GuardDuty
                console, or run the ListDetectors API.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/detector/{DetectorId}/threatentityset"),
            path_params=[param[str]("DetectorId", detector_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DetectorThreatentitysetRequest | DetectorThreatentitysetRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateThreatEntitySetResponse],
            error_mapper=create_threat_entity_set_error_mapper,
            request_options=request_options,
        )

    async def delete_threat_entity_set(
        self, detector_id: str, threat_entity_set_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteThreatEntitySetErrorBody]:
        """Deletes the threat entity set that is associated with the specified threatEntitySetId.

        Args:
            detector_id: The unique ID of the detector associated with the threat entity set resource. To find the
                detectorId in the current Region, see the Settings page in the GuardDuty console, or run the
                ListDetectors API.
            threat_entity_set_id: The unique ID that helps GuardDuty identify which threat entity set needs to be
                deleted.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/detector/{DetectorId}/threatentityset/{ThreatEntitySetId}"),
            path_params=[param[str]("DetectorId", detector_id), param[str]("ThreatEntitySetId", threat_entity_set_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=delete_threat_entity_set_error_mapper,
            request_options=request_options,
        )

    async def get_threat_entity_set(
        self, detector_id: str, threat_entity_set_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetThreatEntitySetResponse, GetThreatEntitySetErrorBody]:
        """Retrieves the threat entity set associated with the specified threatEntitySetId.

        Args:
            detector_id: The unique ID of the detector associated with the threat entity set resource. To find the
                detectorId in the current Region, see the Settings page in the GuardDuty console, or run the
                ListDetectors API.
            threat_entity_set_id: The unique ID that helps GuardDuty identify the threat entity set.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/detector/{DetectorId}/threatentityset/{ThreatEntitySetId}"),
            path_params=[param[str]("DetectorId", detector_id), param[str]("ThreatEntitySetId", threat_entity_set_id)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetThreatEntitySetResponse],
            error_mapper=get_threat_entity_set_error_mapper,
            request_options=request_options,
        )

    async def list_threat_entity_sets(
        self,
        detector_id: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListThreatEntitySetsResponse, ListThreatEntitySetsErrorBody]:
        """Lists the threat entity sets associated with the specified GuardDuty detector ID. If you use this operation
        from a member account, the threat entity sets that are returned as a response, belong to the administrator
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
            url_template=self._server.default("/detector/{DetectorId}/threatentityset"),
            path_params=[param[str]("DetectorId", detector_id)],
            query_params=[param[int | None]("maxResults", max_results), param[str | None]("nextToken", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListThreatEntitySetsResponse],
            error_mapper=list_threat_entity_sets_error_mapper,
            request_options=request_options,
        )

    async def update_threat_entity_set(
        self,
        detector_id: str,
        threat_entity_set_id: str,
        *,
        body: (
            DetectorThreatentitysetRequestUpdateThreatEntitySet
            | DetectorThreatentitysetRequestUpdateThreatEntitySetDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UpdateThreatEntitySetErrorBody]:
        """Updates the threat entity set associated with the specified threatEntitySetId.

        Args:
            detector_id: The unique ID of the GuardDuty detector associated with the threat entity set that you want to
                update. To find the detectorId in the current Region, see the Settings page in the GuardDuty console, or
                run the ListDetectors API.
            threat_entity_set_id: The ID returned by GuardDuty after updating the threat entity set resource.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/detector/{DetectorId}/threatentityset/{ThreatEntitySetId}"),
            path_params=[param[str]("DetectorId", detector_id), param[str]("ThreatEntitySetId", threat_entity_set_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    DetectorThreatentitysetRequestUpdateThreatEntitySet
                    | DetectorThreatentitysetRequestUpdateThreatEntitySetDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=update_threat_entity_set_error_mapper,
            request_options=request_options,
        )
