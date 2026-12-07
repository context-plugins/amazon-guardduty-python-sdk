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
from ..errors.create_filter2_error import CreateFilter2ErrorBody, create_filter2_error_mapper
from ..errors.delete_filter2_error import DeleteFilter2ErrorBody, delete_filter2_error_mapper
from ..errors.get_filter2_error import GetFilter2ErrorBody, get_filter2_error_mapper
from ..errors.list_filters2_error import ListFilters2ErrorBody, list_filters2_error_mapper
from ..errors.update_filter2_error import UpdateFilter2ErrorBody, update_filter2_error_mapper
from ..models.create_filter_response import CreateFilterResponse
from ..models.detector_filter_request import DetectorFilterRequest, DetectorFilterRequestDict
from ..models.detector_filter_request_update_filter import (
    DetectorFilterRequestUpdateFilter,
    DetectorFilterRequestUpdateFilterDict,
)
from ..models.get_filter_response import GetFilterResponse
from ..models.list_filters_response import ListFiltersResponse
from ..models.update_filter_response import UpdateFilterResponse
from ..server.server import Server


class Filter:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = FilterWithRawResponse(client, server, auth)

    def create_filter2(
        self,
        detector_id: str,
        *,
        body: DetectorFilterRequest | DetectorFilterRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateFilterResponse:
        """Creates a filter using the specified finding criteria. The maximum number of saved filters per Amazon Web
        Services account per Region is 100. For more information, see Quotas for GuardDuty.

        Args:
            detector_id: The detector ID associated with the GuardDuty account for which you want to create a filter. To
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
        return unwrap(self._with_raw_response.create_filter2(detector_id, body=body, request_options=request_options))

    def delete_filter2(
        self, detector_id: str, filter_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Deletes the filter specified by the filter name.

        Args:
            detector_id: The unique ID of the detector that is associated with the filter. To find the detectorId in the
                current Region, see the Settings page in the GuardDuty console, or run the ListDetectors API.
            filter_name: The name of the filter that you want to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException InternalServerErrorException ``error`` is ``BadRequestException |
                InternalServerErrorException | RawError``."""
        return unwrap(self._with_raw_response.delete_filter2(detector_id, filter_name, request_options=request_options))

    def get_filter2(
        self, detector_id: str, filter_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetFilterResponse:
        """Returns the details of the filter specified by the filter name.

        Args:
            detector_id: The unique ID of the detector that is associated with this filter. To find the detectorId in
                the current Region, see the Settings page in the GuardDuty console, or run the ListDetectors API.
            filter_name: The name of the filter you want to get.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException InternalServerErrorException ``error`` is ``BadRequestException |
                InternalServerErrorException | RawError``."""
        return unwrap(self._with_raw_response.get_filter2(detector_id, filter_name, request_options=request_options))

    def list_filters2(
        self,
        detector_id: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListFiltersResponse:
        """Returns a paginated list of the current filters.

        Args:
            detector_id: The unique ID of the detector that is associated with the filter. To find the detectorId in the
                current Region, see the Settings page in the GuardDuty console, or run the ListDetectors API.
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
            self._with_raw_response.list_filters2(
                detector_id, max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    def update_filter2(
        self,
        detector_id: str,
        filter_name: str,
        *,
        body: DetectorFilterRequestUpdateFilter | DetectorFilterRequestUpdateFilterDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UpdateFilterResponse:
        """Updates the filter specified by the filter name.

        Args:
            detector_id: The unique ID of the detector that specifies the GuardDuty service where you want to update a
                filter. To find the detectorId in the current Region, see the Settings page in the GuardDuty console, or
                run the ListDetectors API.
            filter_name: The name of the filter.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException InternalServerErrorException ``error`` is ``BadRequestException |
                InternalServerErrorException | RawError``."""
        return unwrap(
            self._with_raw_response.update_filter2(detector_id, filter_name, body=body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> FilterWithRawResponse:
        return self._with_raw_response


class AsyncFilter:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncFilterWithRawResponse(client, server, auth)

    async def create_filter2(
        self,
        detector_id: str,
        *,
        body: DetectorFilterRequest | DetectorFilterRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateFilterResponse:
        """Creates a filter using the specified finding criteria. The maximum number of saved filters per Amazon Web
        Services account per Region is 100. For more information, see Quotas for GuardDuty.

        Args:
            detector_id: The detector ID associated with the GuardDuty account for which you want to create a filter. To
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
            await self._with_raw_response.create_filter2(detector_id, body=body, request_options=request_options)
        )

    async def delete_filter2(
        self, detector_id: str, filter_name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Deletes the filter specified by the filter name.

        Args:
            detector_id: The unique ID of the detector that is associated with the filter. To find the detectorId in the
                current Region, see the Settings page in the GuardDuty console, or run the ListDetectors API.
            filter_name: The name of the filter that you want to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException InternalServerErrorException ``error`` is ``BadRequestException |
                InternalServerErrorException | RawError``."""
        return unwrap(
            await self._with_raw_response.delete_filter2(detector_id, filter_name, request_options=request_options)
        )

    async def get_filter2(
        self, detector_id: str, filter_name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetFilterResponse:
        """Returns the details of the filter specified by the filter name.

        Args:
            detector_id: The unique ID of the detector that is associated with this filter. To find the detectorId in
                the current Region, see the Settings page in the GuardDuty console, or run the ListDetectors API.
            filter_name: The name of the filter you want to get.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException InternalServerErrorException ``error`` is ``BadRequestException |
                InternalServerErrorException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_filter2(detector_id, filter_name, request_options=request_options)
        )

    async def list_filters2(
        self,
        detector_id: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListFiltersResponse:
        """Returns a paginated list of the current filters.

        Args:
            detector_id: The unique ID of the detector that is associated with the filter. To find the detectorId in the
                current Region, see the Settings page in the GuardDuty console, or run the ListDetectors API.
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
            await self._with_raw_response.list_filters2(
                detector_id, max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    async def update_filter2(
        self,
        detector_id: str,
        filter_name: str,
        *,
        body: DetectorFilterRequestUpdateFilter | DetectorFilterRequestUpdateFilterDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UpdateFilterResponse:
        """Updates the filter specified by the filter name.

        Args:
            detector_id: The unique ID of the detector that specifies the GuardDuty service where you want to update a
                filter. To find the detectorId in the current Region, see the Settings page in the GuardDuty console, or
                run the ListDetectors API.
            filter_name: The name of the filter.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException InternalServerErrorException ``error`` is ``BadRequestException |
                InternalServerErrorException | RawError``."""
        return unwrap(
            await self._with_raw_response.update_filter2(
                detector_id, filter_name, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncFilterWithRawResponse:
        return self._with_raw_response


class FilterWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_filter2(
        self,
        detector_id: str,
        *,
        body: DetectorFilterRequest | DetectorFilterRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateFilterResponse, CreateFilter2ErrorBody]:
        """Creates a filter using the specified finding criteria. The maximum number of saved filters per Amazon Web
        Services account per Region is 100. For more information, see Quotas for GuardDuty.

        Args:
            detector_id: The detector ID associated with the GuardDuty account for which you want to create a filter. To
                find the detectorId in the current Region, see the Settings page in the GuardDuty console, or run the
                ListDetectors API.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/detector/{DetectorId}/filter"),
            path_params=[param[str]("DetectorId", detector_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DetectorFilterRequest | DetectorFilterRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateFilterResponse],
            error_mapper=create_filter2_error_mapper,
            request_options=request_options,
        )

    def delete_filter2(
        self, detector_id: str, filter_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteFilter2ErrorBody]:
        """Deletes the filter specified by the filter name.

        Args:
            detector_id: The unique ID of the detector that is associated with the filter. To find the detectorId in the
                current Region, see the Settings page in the GuardDuty console, or run the ListDetectors API.
            filter_name: The name of the filter that you want to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/detector/{DetectorId}/filter/{FilterName}"),
            path_params=[param[str]("DetectorId", detector_id), param[str]("FilterName", filter_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=delete_filter2_error_mapper,
            request_options=request_options,
        )

    def get_filter2(
        self, detector_id: str, filter_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetFilterResponse, GetFilter2ErrorBody]:
        """Returns the details of the filter specified by the filter name.

        Args:
            detector_id: The unique ID of the detector that is associated with this filter. To find the detectorId in
                the current Region, see the Settings page in the GuardDuty console, or run the ListDetectors API.
            filter_name: The name of the filter you want to get.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/detector/{DetectorId}/filter/{FilterName}"),
            path_params=[param[str]("DetectorId", detector_id), param[str]("FilterName", filter_name)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetFilterResponse],
            error_mapper=get_filter2_error_mapper,
            request_options=request_options,
        )

    def list_filters2(
        self,
        detector_id: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListFiltersResponse, ListFilters2ErrorBody]:
        """Returns a paginated list of the current filters.

        Args:
            detector_id: The unique ID of the detector that is associated with the filter. To find the detectorId in the
                current Region, see the Settings page in the GuardDuty console, or run the ListDetectors API.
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
            url_template=self._server.default("/detector/{DetectorId}/filter"),
            path_params=[param[str]("DetectorId", detector_id)],
            query_params=[param[int | None]("maxResults", max_results), param[str | None]("nextToken", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListFiltersResponse],
            error_mapper=list_filters2_error_mapper,
            request_options=request_options,
        )

    def update_filter2(
        self,
        detector_id: str,
        filter_name: str,
        *,
        body: DetectorFilterRequestUpdateFilter | DetectorFilterRequestUpdateFilterDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateFilterResponse, UpdateFilter2ErrorBody]:
        """Updates the filter specified by the filter name.

        Args:
            detector_id: The unique ID of the detector that specifies the GuardDuty service where you want to update a
                filter. To find the detectorId in the current Region, see the Settings page in the GuardDuty console, or
                run the ListDetectors API.
            filter_name: The name of the filter.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/detector/{DetectorId}/filter/{FilterName}"),
            path_params=[param[str]("DetectorId", detector_id), param[str]("FilterName", filter_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DetectorFilterRequestUpdateFilter | DetectorFilterRequestUpdateFilterDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[UpdateFilterResponse],
            error_mapper=update_filter2_error_mapper,
            request_options=request_options,
        )


class AsyncFilterWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_filter2(
        self,
        detector_id: str,
        *,
        body: DetectorFilterRequest | DetectorFilterRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateFilterResponse, CreateFilter2ErrorBody]:
        """Creates a filter using the specified finding criteria. The maximum number of saved filters per Amazon Web
        Services account per Region is 100. For more information, see Quotas for GuardDuty.

        Args:
            detector_id: The detector ID associated with the GuardDuty account for which you want to create a filter. To
                find the detectorId in the current Region, see the Settings page in the GuardDuty console, or run the
                ListDetectors API.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/detector/{DetectorId}/filter"),
            path_params=[param[str]("DetectorId", detector_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DetectorFilterRequest | DetectorFilterRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateFilterResponse],
            error_mapper=create_filter2_error_mapper,
            request_options=request_options,
        )

    async def delete_filter2(
        self, detector_id: str, filter_name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteFilter2ErrorBody]:
        """Deletes the filter specified by the filter name.

        Args:
            detector_id: The unique ID of the detector that is associated with the filter. To find the detectorId in the
                current Region, see the Settings page in the GuardDuty console, or run the ListDetectors API.
            filter_name: The name of the filter that you want to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/detector/{DetectorId}/filter/{FilterName}"),
            path_params=[param[str]("DetectorId", detector_id), param[str]("FilterName", filter_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=delete_filter2_error_mapper,
            request_options=request_options,
        )

    async def get_filter2(
        self, detector_id: str, filter_name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetFilterResponse, GetFilter2ErrorBody]:
        """Returns the details of the filter specified by the filter name.

        Args:
            detector_id: The unique ID of the detector that is associated with this filter. To find the detectorId in
                the current Region, see the Settings page in the GuardDuty console, or run the ListDetectors API.
            filter_name: The name of the filter you want to get.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/detector/{DetectorId}/filter/{FilterName}"),
            path_params=[param[str]("DetectorId", detector_id), param[str]("FilterName", filter_name)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetFilterResponse],
            error_mapper=get_filter2_error_mapper,
            request_options=request_options,
        )

    async def list_filters2(
        self,
        detector_id: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListFiltersResponse, ListFilters2ErrorBody]:
        """Returns a paginated list of the current filters.

        Args:
            detector_id: The unique ID of the detector that is associated with the filter. To find the detectorId in the
                current Region, see the Settings page in the GuardDuty console, or run the ListDetectors API.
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
            url_template=self._server.default("/detector/{DetectorId}/filter"),
            path_params=[param[str]("DetectorId", detector_id)],
            query_params=[param[int | None]("maxResults", max_results), param[str | None]("nextToken", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListFiltersResponse],
            error_mapper=list_filters2_error_mapper,
            request_options=request_options,
        )

    async def update_filter2(
        self,
        detector_id: str,
        filter_name: str,
        *,
        body: DetectorFilterRequestUpdateFilter | DetectorFilterRequestUpdateFilterDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateFilterResponse, UpdateFilter2ErrorBody]:
        """Updates the filter specified by the filter name.

        Args:
            detector_id: The unique ID of the detector that specifies the GuardDuty service where you want to update a
                filter. To find the detectorId in the current Region, see the Settings page in the GuardDuty console, or
                run the ListDetectors API.
            filter_name: The name of the filter.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/detector/{DetectorId}/filter/{FilterName}"),
            path_params=[param[str]("DetectorId", detector_id), param[str]("FilterName", filter_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DetectorFilterRequestUpdateFilter | DetectorFilterRequestUpdateFilterDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[UpdateFilterResponse],
            error_mapper=update_filter2_error_mapper,
            request_options=request_options,
        )
