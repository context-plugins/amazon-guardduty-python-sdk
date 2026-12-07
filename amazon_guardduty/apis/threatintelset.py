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
from ..errors.create_threat_intel_set2_error import (
    CreateThreatIntelSet2ErrorBody,
    create_threat_intel_set2_error_mapper,
)
from ..errors.delete_threat_intel_set2_error import (
    DeleteThreatIntelSet2ErrorBody,
    delete_threat_intel_set2_error_mapper,
)
from ..errors.get_threat_intel_set2_error import GetThreatIntelSet2ErrorBody, get_threat_intel_set2_error_mapper
from ..errors.list_threat_intel_sets2_error import ListThreatIntelSets2ErrorBody, list_threat_intel_sets2_error_mapper
from ..errors.update_threat_intel_set2_error import (
    UpdateThreatIntelSet2ErrorBody,
    update_threat_intel_set2_error_mapper,
)
from ..models.create_threat_intel_set_response import CreateThreatIntelSetResponse
from ..models.detector_threatintelset_request import DetectorThreatintelsetRequest, DetectorThreatintelsetRequestDict
from ..models.detector_threatintelset_request_update_threat_intel_set import (
    DetectorThreatintelsetRequestUpdateThreatIntelSet,
    DetectorThreatintelsetRequestUpdateThreatIntelSetDict,
)
from ..models.get_threat_intel_set_response import GetThreatIntelSetResponse
from ..models.list_threat_intel_sets_response import ListThreatIntelSetsResponse
from ..server.server import Server


class Threatintelset:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = ThreatintelsetWithRawResponse(client, server, auth)

    def create_threat_intel_set2(
        self,
        detector_id: str,
        *,
        body: DetectorThreatintelsetRequest | DetectorThreatintelsetRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateThreatIntelSetResponse:
        """Creates a new ThreatIntelSet. ThreatIntelSets consist of known malicious IP addresses. GuardDuty generates
        findings based on ThreatIntelSets. Only users of the administrator account can use this operation.

        Args:
            detector_id: The unique ID of the detector of the GuardDuty account for which you want to create a
                threatIntelSet. To find the detectorId in the current Region, see the Settings page in the GuardDuty
                console, or run the ListDetectors API.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException BadRequestException InternalServerErrorException ``error`` is
                ``BadRequestException | AccessDeniedException | InternalServerErrorException | RawError``."""
        return unwrap(
            self._with_raw_response.create_threat_intel_set2(detector_id, body=body, request_options=request_options)
        )

    def delete_threat_intel_set2(
        self, detector_id: str, threat_intel_set_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Deletes the ThreatIntelSet specified by the ThreatIntelSet ID.

        Args:
            detector_id: The unique ID of the detector that is associated with the threatIntelSet. To find the
                detectorId in the current Region, see the Settings page in the GuardDuty console, or run the
                ListDetectors API.
            threat_intel_set_id: The unique ID of the threatIntelSet that you want to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException InternalServerErrorException ``error`` is ``BadRequestException |
                InternalServerErrorException | RawError``."""
        return unwrap(
            self._with_raw_response.delete_threat_intel_set2(
                detector_id, threat_intel_set_id, request_options=request_options
            ),
        )

    def get_threat_intel_set2(
        self, detector_id: str, threat_intel_set_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetThreatIntelSetResponse:
        """Retrieves the ThreatIntelSet that is specified by the ThreatIntelSet ID.

        Args:
            detector_id: The unique ID of the detector that is associated with the threatIntelSet. To find the
                detectorId in the current Region, see the Settings page in the GuardDuty console, or run the
                ListDetectors API.
            threat_intel_set_id: The unique ID of the threatIntelSet that you want to get.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException InternalServerErrorException ``error`` is ``BadRequestException |
                InternalServerErrorException | RawError``."""
        return unwrap(
            self._with_raw_response.get_threat_intel_set2(
                detector_id, threat_intel_set_id, request_options=request_options
            ),
        )

    def list_threat_intel_sets2(
        self,
        detector_id: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListThreatIntelSetsResponse:
        """Lists the ThreatIntelSets of the GuardDuty service specified by the detector ID. If you use this operation
        from a member account, the ThreatIntelSets associated with the administrator account are returned.

        Args:
            detector_id: The unique ID of the detector that is associated with the threatIntelSet. To find the
                detectorId in the current Region, see the Settings page in the GuardDuty console, or run the
                ListDetectors API.
            max_results: You can use this parameter to indicate the maximum number of items that you want in the
                response. The default value is 50. The maximum value is 50.
            next_token: You can use this parameter to paginate results in the response. Set the value of this parameter
                to null on your first call to the list action. For subsequent calls to the action, fill nextToken in the
                request with the value of NextToken from the previous response to continue listing data.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException InternalServerErrorException ``error`` is ``BadRequestException |
                InternalServerErrorException | RawError``."""
        return unwrap(
            self._with_raw_response.list_threat_intel_sets2(
                detector_id, max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    def update_threat_intel_set2(
        self,
        detector_id: str,
        threat_intel_set_id: str,
        *,
        body: (
            DetectorThreatintelsetRequestUpdateThreatIntelSet
            | DetectorThreatintelsetRequestUpdateThreatIntelSetDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Updates the ThreatIntelSet specified by the ThreatIntelSet ID.

        Args:
            detector_id: The detectorID that specifies the GuardDuty service whose ThreatIntelSet you want to update. To
                find the detectorId in the current Region, see the Settings page in the GuardDuty console, or run the
                ListDetectors API.
            threat_intel_set_id: The unique ID that specifies the ThreatIntelSet that you want to update.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException BadRequestException InternalServerErrorException ``error`` is
                ``BadRequestException | AccessDeniedException | InternalServerErrorException | RawError``."""
        return unwrap(
            self._with_raw_response.update_threat_intel_set2(
                detector_id, threat_intel_set_id, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> ThreatintelsetWithRawResponse:
        return self._with_raw_response


class AsyncThreatintelset:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncThreatintelsetWithRawResponse(client, server, auth)

    async def create_threat_intel_set2(
        self,
        detector_id: str,
        *,
        body: DetectorThreatintelsetRequest | DetectorThreatintelsetRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateThreatIntelSetResponse:
        """Creates a new ThreatIntelSet. ThreatIntelSets consist of known malicious IP addresses. GuardDuty generates
        findings based on ThreatIntelSets. Only users of the administrator account can use this operation.

        Args:
            detector_id: The unique ID of the detector of the GuardDuty account for which you want to create a
                threatIntelSet. To find the detectorId in the current Region, see the Settings page in the GuardDuty
                console, or run the ListDetectors API.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException BadRequestException InternalServerErrorException ``error`` is
                ``BadRequestException | AccessDeniedException | InternalServerErrorException | RawError``."""
        return unwrap(
            await self._with_raw_response.create_threat_intel_set2(
                detector_id, body=body, request_options=request_options
            ),
        )

    async def delete_threat_intel_set2(
        self, detector_id: str, threat_intel_set_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Deletes the ThreatIntelSet specified by the ThreatIntelSet ID.

        Args:
            detector_id: The unique ID of the detector that is associated with the threatIntelSet. To find the
                detectorId in the current Region, see the Settings page in the GuardDuty console, or run the
                ListDetectors API.
            threat_intel_set_id: The unique ID of the threatIntelSet that you want to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException InternalServerErrorException ``error`` is ``BadRequestException |
                InternalServerErrorException | RawError``."""
        return unwrap(
            await self._with_raw_response.delete_threat_intel_set2(
                detector_id, threat_intel_set_id, request_options=request_options
            ),
        )

    async def get_threat_intel_set2(
        self, detector_id: str, threat_intel_set_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetThreatIntelSetResponse:
        """Retrieves the ThreatIntelSet that is specified by the ThreatIntelSet ID.

        Args:
            detector_id: The unique ID of the detector that is associated with the threatIntelSet. To find the
                detectorId in the current Region, see the Settings page in the GuardDuty console, or run the
                ListDetectors API.
            threat_intel_set_id: The unique ID of the threatIntelSet that you want to get.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException InternalServerErrorException ``error`` is ``BadRequestException |
                InternalServerErrorException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_threat_intel_set2(
                detector_id, threat_intel_set_id, request_options=request_options
            ),
        )

    async def list_threat_intel_sets2(
        self,
        detector_id: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListThreatIntelSetsResponse:
        """Lists the ThreatIntelSets of the GuardDuty service specified by the detector ID. If you use this operation
        from a member account, the ThreatIntelSets associated with the administrator account are returned.

        Args:
            detector_id: The unique ID of the detector that is associated with the threatIntelSet. To find the
                detectorId in the current Region, see the Settings page in the GuardDuty console, or run the
                ListDetectors API.
            max_results: You can use this parameter to indicate the maximum number of items that you want in the
                response. The default value is 50. The maximum value is 50.
            next_token: You can use this parameter to paginate results in the response. Set the value of this parameter
                to null on your first call to the list action. For subsequent calls to the action, fill nextToken in the
                request with the value of NextToken from the previous response to continue listing data.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException InternalServerErrorException ``error`` is ``BadRequestException |
                InternalServerErrorException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_threat_intel_sets2(
                detector_id, max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    async def update_threat_intel_set2(
        self,
        detector_id: str,
        threat_intel_set_id: str,
        *,
        body: (
            DetectorThreatintelsetRequestUpdateThreatIntelSet
            | DetectorThreatintelsetRequestUpdateThreatIntelSetDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Updates the ThreatIntelSet specified by the ThreatIntelSet ID.

        Args:
            detector_id: The detectorID that specifies the GuardDuty service whose ThreatIntelSet you want to update. To
                find the detectorId in the current Region, see the Settings page in the GuardDuty console, or run the
                ListDetectors API.
            threat_intel_set_id: The unique ID that specifies the ThreatIntelSet that you want to update.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException BadRequestException InternalServerErrorException ``error`` is
                ``BadRequestException | AccessDeniedException | InternalServerErrorException | RawError``."""
        return unwrap(
            await self._with_raw_response.update_threat_intel_set2(
                detector_id, threat_intel_set_id, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncThreatintelsetWithRawResponse:
        return self._with_raw_response


class ThreatintelsetWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_threat_intel_set2(
        self,
        detector_id: str,
        *,
        body: DetectorThreatintelsetRequest | DetectorThreatintelsetRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateThreatIntelSetResponse, CreateThreatIntelSet2ErrorBody]:
        """Creates a new ThreatIntelSet. ThreatIntelSets consist of known malicious IP addresses. GuardDuty generates
        findings based on ThreatIntelSets. Only users of the administrator account can use this operation.

        Args:
            detector_id: The unique ID of the detector of the GuardDuty account for which you want to create a
                threatIntelSet. To find the detectorId in the current Region, see the Settings page in the GuardDuty
                console, or run the ListDetectors API.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/detector/{DetectorId}/threatintelset"),
            path_params=[param[str]("DetectorId", detector_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DetectorThreatintelsetRequest | DetectorThreatintelsetRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateThreatIntelSetResponse],
            error_mapper=create_threat_intel_set2_error_mapper,
            request_options=request_options,
        )

    def delete_threat_intel_set2(
        self, detector_id: str, threat_intel_set_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteThreatIntelSet2ErrorBody]:
        """Deletes the ThreatIntelSet specified by the ThreatIntelSet ID.

        Args:
            detector_id: The unique ID of the detector that is associated with the threatIntelSet. To find the
                detectorId in the current Region, see the Settings page in the GuardDuty console, or run the
                ListDetectors API.
            threat_intel_set_id: The unique ID of the threatIntelSet that you want to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/detector/{DetectorId}/threatintelset/{ThreatIntelSetId}"),
            path_params=[param[str]("DetectorId", detector_id), param[str]("ThreatIntelSetId", threat_intel_set_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=delete_threat_intel_set2_error_mapper,
            request_options=request_options,
        )

    def get_threat_intel_set2(
        self, detector_id: str, threat_intel_set_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetThreatIntelSetResponse, GetThreatIntelSet2ErrorBody]:
        """Retrieves the ThreatIntelSet that is specified by the ThreatIntelSet ID.

        Args:
            detector_id: The unique ID of the detector that is associated with the threatIntelSet. To find the
                detectorId in the current Region, see the Settings page in the GuardDuty console, or run the
                ListDetectors API.
            threat_intel_set_id: The unique ID of the threatIntelSet that you want to get.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/detector/{DetectorId}/threatintelset/{ThreatIntelSetId}"),
            path_params=[param[str]("DetectorId", detector_id), param[str]("ThreatIntelSetId", threat_intel_set_id)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetThreatIntelSetResponse],
            error_mapper=get_threat_intel_set2_error_mapper,
            request_options=request_options,
        )

    def list_threat_intel_sets2(
        self,
        detector_id: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListThreatIntelSetsResponse, ListThreatIntelSets2ErrorBody]:
        """Lists the ThreatIntelSets of the GuardDuty service specified by the detector ID. If you use this operation
        from a member account, the ThreatIntelSets associated with the administrator account are returned.

        Args:
            detector_id: The unique ID of the detector that is associated with the threatIntelSet. To find the
                detectorId in the current Region, see the Settings page in the GuardDuty console, or run the
                ListDetectors API.
            max_results: You can use this parameter to indicate the maximum number of items that you want in the
                response. The default value is 50. The maximum value is 50.
            next_token: You can use this parameter to paginate results in the response. Set the value of this parameter
                to null on your first call to the list action. For subsequent calls to the action, fill nextToken in the
                request with the value of NextToken from the previous response to continue listing data.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/detector/{DetectorId}/threatintelset"),
            path_params=[param[str]("DetectorId", detector_id)],
            query_params=[param[int | None]("maxResults", max_results), param[str | None]("nextToken", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListThreatIntelSetsResponse],
            error_mapper=list_threat_intel_sets2_error_mapper,
            request_options=request_options,
        )

    def update_threat_intel_set2(
        self,
        detector_id: str,
        threat_intel_set_id: str,
        *,
        body: (
            DetectorThreatintelsetRequestUpdateThreatIntelSet
            | DetectorThreatintelsetRequestUpdateThreatIntelSetDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UpdateThreatIntelSet2ErrorBody]:
        """Updates the ThreatIntelSet specified by the ThreatIntelSet ID.

        Args:
            detector_id: The detectorID that specifies the GuardDuty service whose ThreatIntelSet you want to update. To
                find the detectorId in the current Region, see the Settings page in the GuardDuty console, or run the
                ListDetectors API.
            threat_intel_set_id: The unique ID that specifies the ThreatIntelSet that you want to update.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/detector/{DetectorId}/threatintelset/{ThreatIntelSetId}"),
            path_params=[param[str]("DetectorId", detector_id), param[str]("ThreatIntelSetId", threat_intel_set_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    DetectorThreatintelsetRequestUpdateThreatIntelSet
                    | DetectorThreatintelsetRequestUpdateThreatIntelSetDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=update_threat_intel_set2_error_mapper,
            request_options=request_options,
        )


class AsyncThreatintelsetWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_threat_intel_set2(
        self,
        detector_id: str,
        *,
        body: DetectorThreatintelsetRequest | DetectorThreatintelsetRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateThreatIntelSetResponse, CreateThreatIntelSet2ErrorBody]:
        """Creates a new ThreatIntelSet. ThreatIntelSets consist of known malicious IP addresses. GuardDuty generates
        findings based on ThreatIntelSets. Only users of the administrator account can use this operation.

        Args:
            detector_id: The unique ID of the detector of the GuardDuty account for which you want to create a
                threatIntelSet. To find the detectorId in the current Region, see the Settings page in the GuardDuty
                console, or run the ListDetectors API.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/detector/{DetectorId}/threatintelset"),
            path_params=[param[str]("DetectorId", detector_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DetectorThreatintelsetRequest | DetectorThreatintelsetRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateThreatIntelSetResponse],
            error_mapper=create_threat_intel_set2_error_mapper,
            request_options=request_options,
        )

    async def delete_threat_intel_set2(
        self, detector_id: str, threat_intel_set_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteThreatIntelSet2ErrorBody]:
        """Deletes the ThreatIntelSet specified by the ThreatIntelSet ID.

        Args:
            detector_id: The unique ID of the detector that is associated with the threatIntelSet. To find the
                detectorId in the current Region, see the Settings page in the GuardDuty console, or run the
                ListDetectors API.
            threat_intel_set_id: The unique ID of the threatIntelSet that you want to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/detector/{DetectorId}/threatintelset/{ThreatIntelSetId}"),
            path_params=[param[str]("DetectorId", detector_id), param[str]("ThreatIntelSetId", threat_intel_set_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=delete_threat_intel_set2_error_mapper,
            request_options=request_options,
        )

    async def get_threat_intel_set2(
        self, detector_id: str, threat_intel_set_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetThreatIntelSetResponse, GetThreatIntelSet2ErrorBody]:
        """Retrieves the ThreatIntelSet that is specified by the ThreatIntelSet ID.

        Args:
            detector_id: The unique ID of the detector that is associated with the threatIntelSet. To find the
                detectorId in the current Region, see the Settings page in the GuardDuty console, or run the
                ListDetectors API.
            threat_intel_set_id: The unique ID of the threatIntelSet that you want to get.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/detector/{DetectorId}/threatintelset/{ThreatIntelSetId}"),
            path_params=[param[str]("DetectorId", detector_id), param[str]("ThreatIntelSetId", threat_intel_set_id)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetThreatIntelSetResponse],
            error_mapper=get_threat_intel_set2_error_mapper,
            request_options=request_options,
        )

    async def list_threat_intel_sets2(
        self,
        detector_id: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListThreatIntelSetsResponse, ListThreatIntelSets2ErrorBody]:
        """Lists the ThreatIntelSets of the GuardDuty service specified by the detector ID. If you use this operation
        from a member account, the ThreatIntelSets associated with the administrator account are returned.

        Args:
            detector_id: The unique ID of the detector that is associated with the threatIntelSet. To find the
                detectorId in the current Region, see the Settings page in the GuardDuty console, or run the
                ListDetectors API.
            max_results: You can use this parameter to indicate the maximum number of items that you want in the
                response. The default value is 50. The maximum value is 50.
            next_token: You can use this parameter to paginate results in the response. Set the value of this parameter
                to null on your first call to the list action. For subsequent calls to the action, fill nextToken in the
                request with the value of NextToken from the previous response to continue listing data.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/detector/{DetectorId}/threatintelset"),
            path_params=[param[str]("DetectorId", detector_id)],
            query_params=[param[int | None]("maxResults", max_results), param[str | None]("nextToken", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListThreatIntelSetsResponse],
            error_mapper=list_threat_intel_sets2_error_mapper,
            request_options=request_options,
        )

    async def update_threat_intel_set2(
        self,
        detector_id: str,
        threat_intel_set_id: str,
        *,
        body: (
            DetectorThreatintelsetRequestUpdateThreatIntelSet
            | DetectorThreatintelsetRequestUpdateThreatIntelSetDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UpdateThreatIntelSet2ErrorBody]:
        """Updates the ThreatIntelSet specified by the ThreatIntelSet ID.

        Args:
            detector_id: The detectorID that specifies the GuardDuty service whose ThreatIntelSet you want to update. To
                find the detectorId in the current Region, see the Settings page in the GuardDuty console, or run the
                ListDetectors API.
            threat_intel_set_id: The unique ID that specifies the ThreatIntelSet that you want to update.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/detector/{DetectorId}/threatintelset/{ThreatIntelSetId}"),
            path_params=[param[str]("DetectorId", detector_id), param[str]("ThreatIntelSetId", threat_intel_set_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    DetectorThreatintelsetRequestUpdateThreatIntelSet
                    | DetectorThreatintelsetRequestUpdateThreatIntelSetDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=update_threat_intel_set2_error_mapper,
            request_options=request_options,
        )
