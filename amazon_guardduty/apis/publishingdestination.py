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
from ..errors.create_publishing_destination2_error import (
    CreatePublishingDestination2ErrorBody,
    create_publishing_destination2_error_mapper,
)
from ..errors.delete_publishing_destination2_error import (
    DeletePublishingDestination2ErrorBody,
    delete_publishing_destination2_error_mapper,
)
from ..errors.describe_publishing_destination2_error import (
    DescribePublishingDestination2ErrorBody,
    describe_publishing_destination2_error_mapper,
)
from ..errors.list_publishing_destinations2_error import (
    ListPublishingDestinations2ErrorBody,
    list_publishing_destinations2_error_mapper,
)
from ..errors.update_publishing_destination2_error import (
    UpdatePublishingDestination2ErrorBody,
    update_publishing_destination2_error_mapper,
)
from ..models.create_publishing_destination_response import CreatePublishingDestinationResponse
from ..models.describe_publishing_destination_response import DescribePublishingDestinationResponse
from ..models.detector_publishing_destination_request import (
    DetectorPublishingDestinationRequest,
    DetectorPublishingDestinationRequestDict,
)
from ..models.detector_publishing_destination_request_update_publishing_destination import (
    DetectorPublishingDestinationRequestUpdatePublishingDestination,
    DetectorPublishingDestinationRequestUpdatePublishingDestinationDict,
)
from ..models.list_publishing_destinations_response import ListPublishingDestinationsResponse
from ..server.server import Server


class Publishingdestination:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = PublishingdestinationWithRawResponse(client, server, auth)

    def create_publishing_destination2(
        self,
        detector_id: str,
        *,
        body: DetectorPublishingDestinationRequest | DetectorPublishingDestinationRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreatePublishingDestinationResponse:
        """Creates a publishing destination where you can export your GuardDuty findings. Before you start exporting the
        findings, the destination resource must exist.

        Args:
            detector_id: The ID of the GuardDuty detector associated with the publishing destination. To find the
                detectorId in the current Region, see the Settings page in the GuardDuty console, or run the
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
            self._with_raw_response.create_publishing_destination2(
                detector_id, body=body, request_options=request_options
            ),
        )

    def delete_publishing_destination2(
        self, detector_id: str, destination_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Deletes the publishing definition with the specified destinationId.

        Args:
            detector_id: The unique ID of the detector associated with the publishing destination to delete. To find the
                detectorId in the current Region, see the Settings page in the GuardDuty console, or run the
                ListDetectors API.
            destination_id: The ID of the publishing destination to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException InternalServerErrorException ``error`` is ``BadRequestException |
                InternalServerErrorException | RawError``."""
        return unwrap(
            self._with_raw_response.delete_publishing_destination2(
                detector_id, destination_id, request_options=request_options
            ),
        )

    def describe_publishing_destination2(
        self, detector_id: str, destination_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> DescribePublishingDestinationResponse:
        """Returns information about the publishing destination specified by the provided destinationId.

        Args:
            detector_id: The unique ID of the detector associated with the publishing destination to retrieve. To find
                the detectorId in the current Region, see the Settings page in the GuardDuty console, or run the
                ListDetectors API.
            destination_id: The ID of the publishing destination to retrieve.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException InternalServerErrorException ``error`` is ``BadRequestException |
                InternalServerErrorException | RawError``."""
        return unwrap(
            self._with_raw_response.describe_publishing_destination2(
                detector_id, destination_id, request_options=request_options
            ),
        )

    def list_publishing_destinations2(
        self,
        detector_id: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListPublishingDestinationsResponse:
        """Returns a list of publishing destinations associated with the specified detectorId.

        Args:
            detector_id: The detector ID for which you want to retrieve the publishing destination. To find the
                detectorId in the current Region, see the Settings page in the GuardDuty console, or run the
                ListDetectors API.
            max_results: The maximum number of results to return in the response.
            next_token: A token to use for paginating results that are returned in the response. Set the value of this
                parameter to null for the first request to a list action. For subsequent calls, use the NextToken value
                returned from the previous request to continue listing results after the first page.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException InternalServerErrorException ``error`` is ``BadRequestException |
                InternalServerErrorException | RawError``."""
        return unwrap(
            self._with_raw_response.list_publishing_destinations2(
                detector_id, max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    def update_publishing_destination2(
        self,
        detector_id: str,
        destination_id: str,
        *,
        body: (
            DetectorPublishingDestinationRequestUpdatePublishingDestination
            | DetectorPublishingDestinationRequestUpdatePublishingDestinationDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Updates information about the publishing destination specified by the destinationId.

        Args:
            detector_id: The ID of the detector associated with the publishing destinations to update. To find the
                detectorId in the current Region, see the Settings page in the GuardDuty console, or run the
                ListDetectors API.
            destination_id: The ID of the publishing destination to update.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException InternalServerErrorException ``error`` is ``BadRequestException |
                InternalServerErrorException | RawError``."""
        return unwrap(
            self._with_raw_response.update_publishing_destination2(
                detector_id, destination_id, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> PublishingdestinationWithRawResponse:
        return self._with_raw_response


class AsyncPublishingdestination:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncPublishingdestinationWithRawResponse(client, server, auth)

    async def create_publishing_destination2(
        self,
        detector_id: str,
        *,
        body: DetectorPublishingDestinationRequest | DetectorPublishingDestinationRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreatePublishingDestinationResponse:
        """Creates a publishing destination where you can export your GuardDuty findings. Before you start exporting the
        findings, the destination resource must exist.

        Args:
            detector_id: The ID of the GuardDuty detector associated with the publishing destination. To find the
                detectorId in the current Region, see the Settings page in the GuardDuty console, or run the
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
            await self._with_raw_response.create_publishing_destination2(
                detector_id, body=body, request_options=request_options
            ),
        )

    async def delete_publishing_destination2(
        self, detector_id: str, destination_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Deletes the publishing definition with the specified destinationId.

        Args:
            detector_id: The unique ID of the detector associated with the publishing destination to delete. To find the
                detectorId in the current Region, see the Settings page in the GuardDuty console, or run the
                ListDetectors API.
            destination_id: The ID of the publishing destination to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException InternalServerErrorException ``error`` is ``BadRequestException |
                InternalServerErrorException | RawError``."""
        return unwrap(
            await self._with_raw_response.delete_publishing_destination2(
                detector_id, destination_id, request_options=request_options
            ),
        )

    async def describe_publishing_destination2(
        self, detector_id: str, destination_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> DescribePublishingDestinationResponse:
        """Returns information about the publishing destination specified by the provided destinationId.

        Args:
            detector_id: The unique ID of the detector associated with the publishing destination to retrieve. To find
                the detectorId in the current Region, see the Settings page in the GuardDuty console, or run the
                ListDetectors API.
            destination_id: The ID of the publishing destination to retrieve.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException InternalServerErrorException ``error`` is ``BadRequestException |
                InternalServerErrorException | RawError``."""
        return unwrap(
            await self._with_raw_response.describe_publishing_destination2(
                detector_id, destination_id, request_options=request_options
            ),
        )

    async def list_publishing_destinations2(
        self,
        detector_id: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListPublishingDestinationsResponse:
        """Returns a list of publishing destinations associated with the specified detectorId.

        Args:
            detector_id: The detector ID for which you want to retrieve the publishing destination. To find the
                detectorId in the current Region, see the Settings page in the GuardDuty console, or run the
                ListDetectors API.
            max_results: The maximum number of results to return in the response.
            next_token: A token to use for paginating results that are returned in the response. Set the value of this
                parameter to null for the first request to a list action. For subsequent calls, use the NextToken value
                returned from the previous request to continue listing results after the first page.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException InternalServerErrorException ``error`` is ``BadRequestException |
                InternalServerErrorException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_publishing_destinations2(
                detector_id, max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    async def update_publishing_destination2(
        self,
        detector_id: str,
        destination_id: str,
        *,
        body: (
            DetectorPublishingDestinationRequestUpdatePublishingDestination
            | DetectorPublishingDestinationRequestUpdatePublishingDestinationDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Updates information about the publishing destination specified by the destinationId.

        Args:
            detector_id: The ID of the detector associated with the publishing destinations to update. To find the
                detectorId in the current Region, see the Settings page in the GuardDuty console, or run the
                ListDetectors API.
            destination_id: The ID of the publishing destination to update.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException InternalServerErrorException ``error`` is ``BadRequestException |
                InternalServerErrorException | RawError``."""
        return unwrap(
            await self._with_raw_response.update_publishing_destination2(
                detector_id, destination_id, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncPublishingdestinationWithRawResponse:
        return self._with_raw_response


class PublishingdestinationWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_publishing_destination2(
        self,
        detector_id: str,
        *,
        body: DetectorPublishingDestinationRequest | DetectorPublishingDestinationRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreatePublishingDestinationResponse, CreatePublishingDestination2ErrorBody]:
        """Creates a publishing destination where you can export your GuardDuty findings. Before you start exporting the
        findings, the destination resource must exist.

        Args:
            detector_id: The ID of the GuardDuty detector associated with the publishing destination. To find the
                detectorId in the current Region, see the Settings page in the GuardDuty console, or run the
                ListDetectors API.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/detector/{DetectorId}/publishingDestination"),
            path_params=[param[str]("DetectorId", detector_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DetectorPublishingDestinationRequest | DetectorPublishingDestinationRequestDict | None](
                body
            ),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreatePublishingDestinationResponse],
            error_mapper=create_publishing_destination2_error_mapper,
            request_options=request_options,
        )

    def delete_publishing_destination2(
        self, detector_id: str, destination_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeletePublishingDestination2ErrorBody]:
        """Deletes the publishing definition with the specified destinationId.

        Args:
            detector_id: The unique ID of the detector associated with the publishing destination to delete. To find the
                detectorId in the current Region, see the Settings page in the GuardDuty console, or run the
                ListDetectors API.
            destination_id: The ID of the publishing destination to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/detector/{DetectorId}/publishingDestination/{DestinationId}"),
            path_params=[param[str]("DetectorId", detector_id), param[str]("DestinationId", destination_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=delete_publishing_destination2_error_mapper,
            request_options=request_options,
        )

    def describe_publishing_destination2(
        self, detector_id: str, destination_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[DescribePublishingDestinationResponse, DescribePublishingDestination2ErrorBody]:
        """Returns information about the publishing destination specified by the provided destinationId.

        Args:
            detector_id: The unique ID of the detector associated with the publishing destination to retrieve. To find
                the detectorId in the current Region, see the Settings page in the GuardDuty console, or run the
                ListDetectors API.
            destination_id: The ID of the publishing destination to retrieve.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/detector/{DetectorId}/publishingDestination/{DestinationId}"),
            path_params=[param[str]("DetectorId", detector_id), param[str]("DestinationId", destination_id)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DescribePublishingDestinationResponse],
            error_mapper=describe_publishing_destination2_error_mapper,
            request_options=request_options,
        )

    def list_publishing_destinations2(
        self,
        detector_id: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListPublishingDestinationsResponse, ListPublishingDestinations2ErrorBody]:
        """Returns a list of publishing destinations associated with the specified detectorId.

        Args:
            detector_id: The detector ID for which you want to retrieve the publishing destination. To find the
                detectorId in the current Region, see the Settings page in the GuardDuty console, or run the
                ListDetectors API.
            max_results: The maximum number of results to return in the response.
            next_token: A token to use for paginating results that are returned in the response. Set the value of this
                parameter to null for the first request to a list action. For subsequent calls, use the NextToken value
                returned from the previous request to continue listing results after the first page.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/detector/{DetectorId}/publishingDestination"),
            path_params=[param[str]("DetectorId", detector_id)],
            query_params=[param[int | None]("maxResults", max_results), param[str | None]("nextToken", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListPublishingDestinationsResponse],
            error_mapper=list_publishing_destinations2_error_mapper,
            request_options=request_options,
        )

    def update_publishing_destination2(
        self,
        detector_id: str,
        destination_id: str,
        *,
        body: (
            DetectorPublishingDestinationRequestUpdatePublishingDestination
            | DetectorPublishingDestinationRequestUpdatePublishingDestinationDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UpdatePublishingDestination2ErrorBody]:
        """Updates information about the publishing destination specified by the destinationId.

        Args:
            detector_id: The ID of the detector associated with the publishing destinations to update. To find the
                detectorId in the current Region, see the Settings page in the GuardDuty console, or run the
                ListDetectors API.
            destination_id: The ID of the publishing destination to update.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/detector/{DetectorId}/publishingDestination/{DestinationId}"),
            path_params=[param[str]("DetectorId", detector_id), param[str]("DestinationId", destination_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    DetectorPublishingDestinationRequestUpdatePublishingDestination
                    | DetectorPublishingDestinationRequestUpdatePublishingDestinationDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=update_publishing_destination2_error_mapper,
            request_options=request_options,
        )


class AsyncPublishingdestinationWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_publishing_destination2(
        self,
        detector_id: str,
        *,
        body: DetectorPublishingDestinationRequest | DetectorPublishingDestinationRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreatePublishingDestinationResponse, CreatePublishingDestination2ErrorBody]:
        """Creates a publishing destination where you can export your GuardDuty findings. Before you start exporting the
        findings, the destination resource must exist.

        Args:
            detector_id: The ID of the GuardDuty detector associated with the publishing destination. To find the
                detectorId in the current Region, see the Settings page in the GuardDuty console, or run the
                ListDetectors API.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/detector/{DetectorId}/publishingDestination"),
            path_params=[param[str]("DetectorId", detector_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DetectorPublishingDestinationRequest | DetectorPublishingDestinationRequestDict | None](
                body
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreatePublishingDestinationResponse],
            error_mapper=create_publishing_destination2_error_mapper,
            request_options=request_options,
        )

    async def delete_publishing_destination2(
        self, detector_id: str, destination_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeletePublishingDestination2ErrorBody]:
        """Deletes the publishing definition with the specified destinationId.

        Args:
            detector_id: The unique ID of the detector associated with the publishing destination to delete. To find the
                detectorId in the current Region, see the Settings page in the GuardDuty console, or run the
                ListDetectors API.
            destination_id: The ID of the publishing destination to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/detector/{DetectorId}/publishingDestination/{DestinationId}"),
            path_params=[param[str]("DetectorId", detector_id), param[str]("DestinationId", destination_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=delete_publishing_destination2_error_mapper,
            request_options=request_options,
        )

    async def describe_publishing_destination2(
        self, detector_id: str, destination_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[DescribePublishingDestinationResponse, DescribePublishingDestination2ErrorBody]:
        """Returns information about the publishing destination specified by the provided destinationId.

        Args:
            detector_id: The unique ID of the detector associated with the publishing destination to retrieve. To find
                the detectorId in the current Region, see the Settings page in the GuardDuty console, or run the
                ListDetectors API.
            destination_id: The ID of the publishing destination to retrieve.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/detector/{DetectorId}/publishingDestination/{DestinationId}"),
            path_params=[param[str]("DetectorId", detector_id), param[str]("DestinationId", destination_id)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DescribePublishingDestinationResponse],
            error_mapper=describe_publishing_destination2_error_mapper,
            request_options=request_options,
        )

    async def list_publishing_destinations2(
        self,
        detector_id: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListPublishingDestinationsResponse, ListPublishingDestinations2ErrorBody]:
        """Returns a list of publishing destinations associated with the specified detectorId.

        Args:
            detector_id: The detector ID for which you want to retrieve the publishing destination. To find the
                detectorId in the current Region, see the Settings page in the GuardDuty console, or run the
                ListDetectors API.
            max_results: The maximum number of results to return in the response.
            next_token: A token to use for paginating results that are returned in the response. Set the value of this
                parameter to null for the first request to a list action. For subsequent calls, use the NextToken value
                returned from the previous request to continue listing results after the first page.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/detector/{DetectorId}/publishingDestination"),
            path_params=[param[str]("DetectorId", detector_id)],
            query_params=[param[int | None]("maxResults", max_results), param[str | None]("nextToken", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListPublishingDestinationsResponse],
            error_mapper=list_publishing_destinations2_error_mapper,
            request_options=request_options,
        )

    async def update_publishing_destination2(
        self,
        detector_id: str,
        destination_id: str,
        *,
        body: (
            DetectorPublishingDestinationRequestUpdatePublishingDestination
            | DetectorPublishingDestinationRequestUpdatePublishingDestinationDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UpdatePublishingDestination2ErrorBody]:
        """Updates information about the publishing destination specified by the destinationId.

        Args:
            detector_id: The ID of the detector associated with the publishing destinations to update. To find the
                detectorId in the current Region, see the Settings page in the GuardDuty console, or run the
                ListDetectors API.
            destination_id: The ID of the publishing destination to update.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/detector/{DetectorId}/publishingDestination/{DestinationId}"),
            path_params=[param[str]("DetectorId", detector_id), param[str]("DestinationId", destination_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    DetectorPublishingDestinationRequestUpdatePublishingDestination
                    | DetectorPublishingDestinationRequestUpdatePublishingDestinationDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=update_publishing_destination2_error_mapper,
            request_options=request_options,
        )
