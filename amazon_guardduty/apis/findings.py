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
from ..errors.archive_findings2_error import ArchiveFindings2ErrorBody, archive_findings2_error_mapper
from ..errors.create_sample_findings2_error import CreateSampleFindings2ErrorBody, create_sample_findings2_error_mapper
from ..errors.get_findings2_error import GetFindings2ErrorBody, get_findings2_error_mapper
from ..errors.get_findings_statistics2_error import (
    GetFindingsStatistics2ErrorBody,
    get_findings_statistics2_error_mapper,
)
from ..errors.list_findings2_error import ListFindings2ErrorBody, list_findings2_error_mapper
from ..errors.unarchive_findings2_error import UnarchiveFindings2ErrorBody, unarchive_findings2_error_mapper
from ..errors.update_findings_feedback2_error import (
    UpdateFindingsFeedback2ErrorBody,
    update_findings_feedback2_error_mapper,
)
from ..models.detector_findings_archive_request import (
    DetectorFindingsArchiveRequest,
    DetectorFindingsArchiveRequestDict,
)
from ..models.detector_findings_create_request import DetectorFindingsCreateRequest, DetectorFindingsCreateRequestDict
from ..models.detector_findings_feedback_request import (
    DetectorFindingsFeedbackRequest,
    DetectorFindingsFeedbackRequestDict,
)
from ..models.detector_findings_get_request import DetectorFindingsGetRequest, DetectorFindingsGetRequestDict
from ..models.detector_findings_request import DetectorFindingsRequest, DetectorFindingsRequestDict
from ..models.detector_findings_statistics_request import (
    DetectorFindingsStatisticsRequest,
    DetectorFindingsStatisticsRequestDict,
)
from ..models.detector_findings_unarchive_request import (
    DetectorFindingsUnarchiveRequest,
    DetectorFindingsUnarchiveRequestDict,
)
from ..models.get_findings_response import GetFindingsResponse
from ..models.get_findings_statistics_response import GetFindingsStatisticsResponse
from ..models.list_findings_response import ListFindingsResponse
from ..server.server import Server


class Findings:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = FindingsWithRawResponse(client, server, auth)

    def archive_findings2(
        self,
        detector_id: str,
        *,
        body: DetectorFindingsArchiveRequest | DetectorFindingsArchiveRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Archives GuardDuty findings that are specified by the list of finding IDs. Only the administrator account can
        archive findings. Member accounts don't have permission to archive findings from their accounts.

        Args:
            detector_id: The ID of the detector that specifies the GuardDuty service whose findings you want to archive.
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
            self._with_raw_response.archive_findings2(detector_id, body=body, request_options=request_options)
        )

    def create_sample_findings2(
        self,
        detector_id: str,
        *,
        body: DetectorFindingsCreateRequest | DetectorFindingsCreateRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Generates sample findings of types specified by the list of finding types. If 'NULL' is specified for
        findingTypes, the API generates sample findings of all supported finding types.

        Args:
            detector_id: The ID of the detector for which you need to create sample findings. To find the detectorId in
                the current Region, see the Settings page in the GuardDuty console, or run the ListDetectors API.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException InternalServerErrorException ``error`` is ``BadRequestException |
                InternalServerErrorException | RawError``."""
        return unwrap(
            self._with_raw_response.create_sample_findings2(detector_id, body=body, request_options=request_options)
        )

    def get_findings2(
        self,
        detector_id: str,
        *,
        body: DetectorFindingsGetRequest | DetectorFindingsGetRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetFindingsResponse:
        """Describes Amazon GuardDuty findings specified by finding IDs.

        Args:
            detector_id: The ID of the detector that specifies the GuardDuty service whose findings you want to
                retrieve. To find the detectorId in the current Region, see the Settings page in the GuardDuty console,
                or run the ListDetectors API.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException InternalServerErrorException ``error`` is ``BadRequestException |
                InternalServerErrorException | RawError``."""
        return unwrap(self._with_raw_response.get_findings2(detector_id, body=body, request_options=request_options))

    def get_findings_statistics2(
        self,
        detector_id: str,
        *,
        body: DetectorFindingsStatisticsRequest | DetectorFindingsStatisticsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetFindingsStatisticsResponse:
        """Lists GuardDuty findings statistics for the specified detector ID. You must provide either
        findingStatisticTypes or groupBy parameter, and not both. You can use the maxResults and orderBy parameters only
        when using groupBy. There might be regional differences because some flags might not be available in all the
        Regions where GuardDuty is currently supported. For more information, see Regions and endpoints.

        Args:
            detector_id: The ID of the detector whose findings statistics you want to retrieve. To find the detectorId
                in the current Region, see the Settings page in the GuardDuty console, or run the ListDetectors API.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException InternalServerErrorException ``error`` is ``BadRequestException |
                InternalServerErrorException | RawError``."""
        return unwrap(
            self._with_raw_response.get_findings_statistics2(detector_id, body=body, request_options=request_options)
        )

    def list_findings2(
        self,
        detector_id: str,
        *,
        body: DetectorFindingsRequest | DetectorFindingsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListFindingsResponse:
        """Lists GuardDuty findings for the specified detector ID. There might be regional differences because some
        flags might not be available in all the Regions where GuardDuty is currently supported. For more information,
        see Regions and endpoints.

        Args:
            detector_id: The ID of the detector that specifies the GuardDuty service whose findings you want to list. To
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
        return unwrap(self._with_raw_response.list_findings2(detector_id, body=body, request_options=request_options))

    def unarchive_findings2(
        self,
        detector_id: str,
        *,
        body: DetectorFindingsUnarchiveRequest | DetectorFindingsUnarchiveRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Unarchives GuardDuty findings specified by the findingIds.

        Args:
            detector_id: The ID of the detector associated with the findings to unarchive. To find the detectorId in the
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
            self._with_raw_response.unarchive_findings2(detector_id, body=body, request_options=request_options)
        )

    def update_findings_feedback2(
        self,
        detector_id: str,
        *,
        body: DetectorFindingsFeedbackRequest | DetectorFindingsFeedbackRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Marks the specified GuardDuty findings as useful or not useful.

        Args:
            detector_id: The ID of the detector that is associated with the findings for which you want to update the
                feedback. To find the detectorId in the current Region, see the Settings page in the GuardDuty console,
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
            self._with_raw_response.update_findings_feedback2(detector_id, body=body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> FindingsWithRawResponse:
        return self._with_raw_response


class AsyncFindings:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncFindingsWithRawResponse(client, server, auth)

    async def archive_findings2(
        self,
        detector_id: str,
        *,
        body: DetectorFindingsArchiveRequest | DetectorFindingsArchiveRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Archives GuardDuty findings that are specified by the list of finding IDs. Only the administrator account can
        archive findings. Member accounts don't have permission to archive findings from their accounts.

        Args:
            detector_id: The ID of the detector that specifies the GuardDuty service whose findings you want to archive.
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
            await self._with_raw_response.archive_findings2(detector_id, body=body, request_options=request_options)
        )

    async def create_sample_findings2(
        self,
        detector_id: str,
        *,
        body: DetectorFindingsCreateRequest | DetectorFindingsCreateRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Generates sample findings of types specified by the list of finding types. If 'NULL' is specified for
        findingTypes, the API generates sample findings of all supported finding types.

        Args:
            detector_id: The ID of the detector for which you need to create sample findings. To find the detectorId in
                the current Region, see the Settings page in the GuardDuty console, or run the ListDetectors API.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException InternalServerErrorException ``error`` is ``BadRequestException |
                InternalServerErrorException | RawError``."""
        return unwrap(
            await self._with_raw_response.create_sample_findings2(
                detector_id, body=body, request_options=request_options
            ),
        )

    async def get_findings2(
        self,
        detector_id: str,
        *,
        body: DetectorFindingsGetRequest | DetectorFindingsGetRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetFindingsResponse:
        """Describes Amazon GuardDuty findings specified by finding IDs.

        Args:
            detector_id: The ID of the detector that specifies the GuardDuty service whose findings you want to
                retrieve. To find the detectorId in the current Region, see the Settings page in the GuardDuty console,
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
            await self._with_raw_response.get_findings2(detector_id, body=body, request_options=request_options)
        )

    async def get_findings_statistics2(
        self,
        detector_id: str,
        *,
        body: DetectorFindingsStatisticsRequest | DetectorFindingsStatisticsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetFindingsStatisticsResponse:
        """Lists GuardDuty findings statistics for the specified detector ID. You must provide either
        findingStatisticTypes or groupBy parameter, and not both. You can use the maxResults and orderBy parameters only
        when using groupBy. There might be regional differences because some flags might not be available in all the
        Regions where GuardDuty is currently supported. For more information, see Regions and endpoints.

        Args:
            detector_id: The ID of the detector whose findings statistics you want to retrieve. To find the detectorId
                in the current Region, see the Settings page in the GuardDuty console, or run the ListDetectors API.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException InternalServerErrorException ``error`` is ``BadRequestException |
                InternalServerErrorException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_findings_statistics2(
                detector_id, body=body, request_options=request_options
            ),
        )

    async def list_findings2(
        self,
        detector_id: str,
        *,
        body: DetectorFindingsRequest | DetectorFindingsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListFindingsResponse:
        """Lists GuardDuty findings for the specified detector ID. There might be regional differences because some
        flags might not be available in all the Regions where GuardDuty is currently supported. For more information,
        see Regions and endpoints.

        Args:
            detector_id: The ID of the detector that specifies the GuardDuty service whose findings you want to list. To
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
            await self._with_raw_response.list_findings2(detector_id, body=body, request_options=request_options)
        )

    async def unarchive_findings2(
        self,
        detector_id: str,
        *,
        body: DetectorFindingsUnarchiveRequest | DetectorFindingsUnarchiveRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Unarchives GuardDuty findings specified by the findingIds.

        Args:
            detector_id: The ID of the detector associated with the findings to unarchive. To find the detectorId in the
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
            await self._with_raw_response.unarchive_findings2(detector_id, body=body, request_options=request_options)
        )

    async def update_findings_feedback2(
        self,
        detector_id: str,
        *,
        body: DetectorFindingsFeedbackRequest | DetectorFindingsFeedbackRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Marks the specified GuardDuty findings as useful or not useful.

        Args:
            detector_id: The ID of the detector that is associated with the findings for which you want to update the
                feedback. To find the detectorId in the current Region, see the Settings page in the GuardDuty console,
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
            await self._with_raw_response.update_findings_feedback2(
                detector_id, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncFindingsWithRawResponse:
        return self._with_raw_response


class FindingsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def archive_findings2(
        self,
        detector_id: str,
        *,
        body: DetectorFindingsArchiveRequest | DetectorFindingsArchiveRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], ArchiveFindings2ErrorBody]:
        """Archives GuardDuty findings that are specified by the list of finding IDs. Only the administrator account can
        archive findings. Member accounts don't have permission to archive findings from their accounts.

        Args:
            detector_id: The ID of the detector that specifies the GuardDuty service whose findings you want to archive.
                To find the detectorId in the current Region, see the Settings page in the GuardDuty console, or run the
                ListDetectors API.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/detector/{DetectorId}/findings/archive"),
            path_params=[param[str]("DetectorId", detector_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DetectorFindingsArchiveRequest | DetectorFindingsArchiveRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=archive_findings2_error_mapper,
            request_options=request_options,
        )

    def create_sample_findings2(
        self,
        detector_id: str,
        *,
        body: DetectorFindingsCreateRequest | DetectorFindingsCreateRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], CreateSampleFindings2ErrorBody]:
        """Generates sample findings of types specified by the list of finding types. If 'NULL' is specified for
        findingTypes, the API generates sample findings of all supported finding types.

        Args:
            detector_id: The ID of the detector for which you need to create sample findings. To find the detectorId in
                the current Region, see the Settings page in the GuardDuty console, or run the ListDetectors API.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/detector/{DetectorId}/findings/create"),
            path_params=[param[str]("DetectorId", detector_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DetectorFindingsCreateRequest | DetectorFindingsCreateRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=create_sample_findings2_error_mapper,
            request_options=request_options,
        )

    def get_findings2(
        self,
        detector_id: str,
        *,
        body: DetectorFindingsGetRequest | DetectorFindingsGetRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetFindingsResponse, GetFindings2ErrorBody]:
        """Describes Amazon GuardDuty findings specified by finding IDs.

        Args:
            detector_id: The ID of the detector that specifies the GuardDuty service whose findings you want to
                retrieve. To find the detectorId in the current Region, see the Settings page in the GuardDuty console,
                or run the ListDetectors API.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/detector/{DetectorId}/findings/get"),
            path_params=[param[str]("DetectorId", detector_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DetectorFindingsGetRequest | DetectorFindingsGetRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetFindingsResponse],
            error_mapper=get_findings2_error_mapper,
            request_options=request_options,
        )

    def get_findings_statistics2(
        self,
        detector_id: str,
        *,
        body: DetectorFindingsStatisticsRequest | DetectorFindingsStatisticsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetFindingsStatisticsResponse, GetFindingsStatistics2ErrorBody]:
        """Lists GuardDuty findings statistics for the specified detector ID. You must provide either
        findingStatisticTypes or groupBy parameter, and not both. You can use the maxResults and orderBy parameters only
        when using groupBy. There might be regional differences because some flags might not be available in all the
        Regions where GuardDuty is currently supported. For more information, see Regions and endpoints.

        Args:
            detector_id: The ID of the detector whose findings statistics you want to retrieve. To find the detectorId
                in the current Region, see the Settings page in the GuardDuty console, or run the ListDetectors API.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/detector/{DetectorId}/findings/statistics"),
            path_params=[param[str]("DetectorId", detector_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DetectorFindingsStatisticsRequest | DetectorFindingsStatisticsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetFindingsStatisticsResponse],
            error_mapper=get_findings_statistics2_error_mapper,
            request_options=request_options,
        )

    def list_findings2(
        self,
        detector_id: str,
        *,
        body: DetectorFindingsRequest | DetectorFindingsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListFindingsResponse, ListFindings2ErrorBody]:
        """Lists GuardDuty findings for the specified detector ID. There might be regional differences because some
        flags might not be available in all the Regions where GuardDuty is currently supported. For more information,
        see Regions and endpoints.

        Args:
            detector_id: The ID of the detector that specifies the GuardDuty service whose findings you want to list. To
                find the detectorId in the current Region, see the Settings page in the GuardDuty console, or run the
                ListDetectors API.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/detector/{DetectorId}/findings"),
            path_params=[param[str]("DetectorId", detector_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DetectorFindingsRequest | DetectorFindingsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListFindingsResponse],
            error_mapper=list_findings2_error_mapper,
            request_options=request_options,
        )

    def unarchive_findings2(
        self,
        detector_id: str,
        *,
        body: DetectorFindingsUnarchiveRequest | DetectorFindingsUnarchiveRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UnarchiveFindings2ErrorBody]:
        """Unarchives GuardDuty findings specified by the findingIds.

        Args:
            detector_id: The ID of the detector associated with the findings to unarchive. To find the detectorId in the
                current Region, see the Settings page in the GuardDuty console, or run the ListDetectors API.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/detector/{DetectorId}/findings/unarchive"),
            path_params=[param[str]("DetectorId", detector_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DetectorFindingsUnarchiveRequest | DetectorFindingsUnarchiveRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=unarchive_findings2_error_mapper,
            request_options=request_options,
        )

    def update_findings_feedback2(
        self,
        detector_id: str,
        *,
        body: DetectorFindingsFeedbackRequest | DetectorFindingsFeedbackRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UpdateFindingsFeedback2ErrorBody]:
        """Marks the specified GuardDuty findings as useful or not useful.

        Args:
            detector_id: The ID of the detector that is associated with the findings for which you want to update the
                feedback. To find the detectorId in the current Region, see the Settings page in the GuardDuty console,
                or run the ListDetectors API.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/detector/{DetectorId}/findings/feedback"),
            path_params=[param[str]("DetectorId", detector_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DetectorFindingsFeedbackRequest | DetectorFindingsFeedbackRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=update_findings_feedback2_error_mapper,
            request_options=request_options,
        )


class AsyncFindingsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def archive_findings2(
        self,
        detector_id: str,
        *,
        body: DetectorFindingsArchiveRequest | DetectorFindingsArchiveRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], ArchiveFindings2ErrorBody]:
        """Archives GuardDuty findings that are specified by the list of finding IDs. Only the administrator account can
        archive findings. Member accounts don't have permission to archive findings from their accounts.

        Args:
            detector_id: The ID of the detector that specifies the GuardDuty service whose findings you want to archive.
                To find the detectorId in the current Region, see the Settings page in the GuardDuty console, or run the
                ListDetectors API.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/detector/{DetectorId}/findings/archive"),
            path_params=[param[str]("DetectorId", detector_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DetectorFindingsArchiveRequest | DetectorFindingsArchiveRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=archive_findings2_error_mapper,
            request_options=request_options,
        )

    async def create_sample_findings2(
        self,
        detector_id: str,
        *,
        body: DetectorFindingsCreateRequest | DetectorFindingsCreateRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], CreateSampleFindings2ErrorBody]:
        """Generates sample findings of types specified by the list of finding types. If 'NULL' is specified for
        findingTypes, the API generates sample findings of all supported finding types.

        Args:
            detector_id: The ID of the detector for which you need to create sample findings. To find the detectorId in
                the current Region, see the Settings page in the GuardDuty console, or run the ListDetectors API.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/detector/{DetectorId}/findings/create"),
            path_params=[param[str]("DetectorId", detector_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DetectorFindingsCreateRequest | DetectorFindingsCreateRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=create_sample_findings2_error_mapper,
            request_options=request_options,
        )

    async def get_findings2(
        self,
        detector_id: str,
        *,
        body: DetectorFindingsGetRequest | DetectorFindingsGetRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetFindingsResponse, GetFindings2ErrorBody]:
        """Describes Amazon GuardDuty findings specified by finding IDs.

        Args:
            detector_id: The ID of the detector that specifies the GuardDuty service whose findings you want to
                retrieve. To find the detectorId in the current Region, see the Settings page in the GuardDuty console,
                or run the ListDetectors API.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/detector/{DetectorId}/findings/get"),
            path_params=[param[str]("DetectorId", detector_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DetectorFindingsGetRequest | DetectorFindingsGetRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetFindingsResponse],
            error_mapper=get_findings2_error_mapper,
            request_options=request_options,
        )

    async def get_findings_statistics2(
        self,
        detector_id: str,
        *,
        body: DetectorFindingsStatisticsRequest | DetectorFindingsStatisticsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetFindingsStatisticsResponse, GetFindingsStatistics2ErrorBody]:
        """Lists GuardDuty findings statistics for the specified detector ID. You must provide either
        findingStatisticTypes or groupBy parameter, and not both. You can use the maxResults and orderBy parameters only
        when using groupBy. There might be regional differences because some flags might not be available in all the
        Regions where GuardDuty is currently supported. For more information, see Regions and endpoints.

        Args:
            detector_id: The ID of the detector whose findings statistics you want to retrieve. To find the detectorId
                in the current Region, see the Settings page in the GuardDuty console, or run the ListDetectors API.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/detector/{DetectorId}/findings/statistics"),
            path_params=[param[str]("DetectorId", detector_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DetectorFindingsStatisticsRequest | DetectorFindingsStatisticsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetFindingsStatisticsResponse],
            error_mapper=get_findings_statistics2_error_mapper,
            request_options=request_options,
        )

    async def list_findings2(
        self,
        detector_id: str,
        *,
        body: DetectorFindingsRequest | DetectorFindingsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListFindingsResponse, ListFindings2ErrorBody]:
        """Lists GuardDuty findings for the specified detector ID. There might be regional differences because some
        flags might not be available in all the Regions where GuardDuty is currently supported. For more information,
        see Regions and endpoints.

        Args:
            detector_id: The ID of the detector that specifies the GuardDuty service whose findings you want to list. To
                find the detectorId in the current Region, see the Settings page in the GuardDuty console, or run the
                ListDetectors API.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/detector/{DetectorId}/findings"),
            path_params=[param[str]("DetectorId", detector_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DetectorFindingsRequest | DetectorFindingsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListFindingsResponse],
            error_mapper=list_findings2_error_mapper,
            request_options=request_options,
        )

    async def unarchive_findings2(
        self,
        detector_id: str,
        *,
        body: DetectorFindingsUnarchiveRequest | DetectorFindingsUnarchiveRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UnarchiveFindings2ErrorBody]:
        """Unarchives GuardDuty findings specified by the findingIds.

        Args:
            detector_id: The ID of the detector associated with the findings to unarchive. To find the detectorId in the
                current Region, see the Settings page in the GuardDuty console, or run the ListDetectors API.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/detector/{DetectorId}/findings/unarchive"),
            path_params=[param[str]("DetectorId", detector_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DetectorFindingsUnarchiveRequest | DetectorFindingsUnarchiveRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=unarchive_findings2_error_mapper,
            request_options=request_options,
        )

    async def update_findings_feedback2(
        self,
        detector_id: str,
        *,
        body: DetectorFindingsFeedbackRequest | DetectorFindingsFeedbackRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UpdateFindingsFeedback2ErrorBody]:
        """Marks the specified GuardDuty findings as useful or not useful.

        Args:
            detector_id: The ID of the detector that is associated with the findings for which you want to update the
                feedback. To find the detectorId in the current Region, see the Settings page in the GuardDuty console,
                or run the ListDetectors API.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/detector/{DetectorId}/findings/feedback"),
            path_params=[param[str]("DetectorId", detector_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DetectorFindingsFeedbackRequest | DetectorFindingsFeedbackRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=update_findings_feedback2_error_mapper,
            request_options=request_options,
        )
