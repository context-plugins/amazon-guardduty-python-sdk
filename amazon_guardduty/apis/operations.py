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
from ..errors.get_coverage_statistics2_error import (
    GetCoverageStatistics2ErrorBody,
    get_coverage_statistics2_error_mapper,
)
from ..errors.get_malware_scan_settings2_error import (
    GetMalwareScanSettings2ErrorBody,
    get_malware_scan_settings2_error_mapper,
)
from ..errors.get_organization_statistics_error import (
    GetOrganizationStatisticsErrorBody,
    get_organization_statistics_error_mapper,
)
from ..errors.get_remaining_free_trial_days2_error import (
    GetRemainingFreeTrialDays2ErrorBody,
    get_remaining_free_trial_days2_error_mapper,
)
from ..errors.get_usage_statistics2_error import GetUsageStatistics2ErrorBody, get_usage_statistics2_error_mapper
from ..errors.list_coverage2_error import ListCoverage2ErrorBody, list_coverage2_error_mapper
from ..errors.send_object_malware_scan_error import (
    SendObjectMalwareScanErrorBody,
    send_object_malware_scan_error_mapper,
)
from ..errors.update_malware_scan_settings2_error import (
    UpdateMalwareScanSettings2ErrorBody,
    update_malware_scan_settings2_error_mapper,
)
from ..models.detector_coverage_request import DetectorCoverageRequest, DetectorCoverageRequestDict
from ..models.detector_coverage_statistics_request import (
    DetectorCoverageStatisticsRequest,
    DetectorCoverageStatisticsRequestDict,
)
from ..models.detector_free_trial_days_remaining_request import (
    DetectorFreeTrialDaysRemainingRequest,
    DetectorFreeTrialDaysRemainingRequestDict,
)
from ..models.detector_usage_statistics_request import (
    DetectorUsageStatisticsRequest,
    DetectorUsageStatisticsRequestDict,
)
from ..models.get_coverage_statistics_response import GetCoverageStatisticsResponse
from ..models.get_malware_scan_settings_response import (
    GetMalwareScanSettingsResponse,
    GetMalwareScanSettingsResponseDict,
)
from ..models.get_organization_statistics_response import GetOrganizationStatisticsResponse
from ..models.get_remaining_free_trial_days_response import GetRemainingFreeTrialDaysResponse
from ..models.get_usage_statistics_response import GetUsageStatisticsResponse
from ..models.list_coverage_response import ListCoverageResponse
from ..models.object_malware_scan_send_request import ObjectMalwareScanSendRequest, ObjectMalwareScanSendRequestDict
from ..server.server import Server


class Operations:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = OperationsWithRawResponse(client, server, auth)

    def get_coverage_statistics2(
        self,
        detector_id: str,
        *,
        body: DetectorCoverageStatisticsRequest | DetectorCoverageStatisticsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetCoverageStatisticsResponse:
        """Retrieves aggregated statistics for your account. If you are a GuardDuty administrator, you can retrieve the
        statistics for all the resources associated with the active member accounts in your organization who have
        enabled Runtime Monitoring and have the GuardDuty security agent running on their resources.

        Args:
            detector_id: The unique ID of the GuardDuty detector. To find the detectorId in the current Region, see the
                Settings page in the GuardDuty console, or run the ListDetectors API.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException InternalServerErrorException ``error`` is ``BadRequestException |
                InternalServerErrorException | RawError``."""
        return unwrap(
            self._with_raw_response.get_coverage_statistics2(detector_id, body=body, request_options=request_options)
        )

    def get_malware_scan_settings2(
        self, detector_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetMalwareScanSettingsResponse:
        """Returns the details of the malware scan settings. There might be regional differences because some data
        sources might not be available in all the Amazon Web Services Regions where GuardDuty is presently supported.
        For more information, see Regions and endpoints.

        Args:
            detector_id: The unique ID of the detector that is associated with this scan. To find the detectorId in the
                current Region, see the Settings page in the GuardDuty console, or run the ListDetectors API.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException InternalServerErrorException ``error`` is ``BadRequestException |
                InternalServerErrorException | RawError``."""
        return unwrap(self._with_raw_response.get_malware_scan_settings2(detector_id, request_options=request_options))

    def get_organization_statistics(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetOrganizationStatisticsResponse:
        """Retrieves how many active member accounts have each feature enabled within GuardDuty. Only a delegated
        GuardDuty administrator of an organization can run this API. When you create a new organization, it might take
        up to 24 hours to generate the statistics for the entire organization.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException InternalServerErrorException ``error`` is ``BadRequestException |
                InternalServerErrorException | RawError``."""
        return unwrap(self._with_raw_response.get_organization_statistics(request_options=request_options))

    def get_remaining_free_trial_days2(
        self,
        detector_id: str,
        *,
        body: DetectorFreeTrialDaysRemainingRequest | DetectorFreeTrialDaysRemainingRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetRemainingFreeTrialDaysResponse:
        """Provides the number of days left for each data source used in the free trial period.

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
            self._with_raw_response.get_remaining_free_trial_days2(
                detector_id, body=body, request_options=request_options
            ),
        )

    def get_usage_statistics2(
        self,
        detector_id: str,
        *,
        body: DetectorUsageStatisticsRequest | DetectorUsageStatisticsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetUsageStatisticsResponse:
        """Lists Amazon GuardDuty usage statistics over the last 30 days for the specified detector ID. For newly
        enabled detectors or data sources, the cost returned will include only the usage so far under 30 days. This may
        differ from the cost metrics in the console, which project usage over 30 days to provide a monthly cost
        estimate. For more information, see Understanding How Usage Costs are Calculated.

        Args:
            detector_id: The ID of the detector that specifies the GuardDuty service whose usage statistics you want to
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
            self._with_raw_response.get_usage_statistics2(detector_id, body=body, request_options=request_options)
        )

    def list_coverage2(
        self,
        detector_id: str,
        *,
        body: DetectorCoverageRequest | DetectorCoverageRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListCoverageResponse:
        """Lists coverage details for your GuardDuty account. If you're a GuardDuty administrator, you can retrieve all
        resources associated with the active member accounts in your organization. Make sure the accounts have Runtime
        Monitoring enabled and GuardDuty agent running on their resources.

        Args:
            detector_id: The unique ID of the detector whose coverage details you want to retrieve. To find the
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
        return unwrap(self._with_raw_response.list_coverage2(detector_id, body=body, request_options=request_options))

    def send_object_malware_scan(
        self,
        *,
        body: ObjectMalwareScanSendRequest | ObjectMalwareScanSendRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Initiates a malware scan for a specific S3 object. This API allows you to perform on-demand malware scanning
        of individual objects in S3 buckets that have Malware Protection for S3 enabled. When you use this API, the
        Amazon Web Services service terms for GuardDuty Malware Protection apply. For more information, see Amazon Web
        Services service terms for GuardDuty Malware Protection.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException BadRequestException InternalServerErrorException ``error`` is
                ``BadRequestException | AccessDeniedException | InternalServerErrorException | RawError``."""
        return unwrap(self._with_raw_response.send_object_malware_scan(body=body, request_options=request_options))

    def update_malware_scan_settings2(
        self,
        detector_id: str,
        *,
        body: GetMalwareScanSettingsResponse | GetMalwareScanSettingsResponseDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Updates the malware scan settings. There might be regional differences because some data sources might not be
        available in all the Amazon Web Services Regions where GuardDuty is presently supported. For more information,
        see Regions and endpoints.

        Args:
            detector_id: The unique ID of the detector that specifies the GuardDuty service where you want to update
                scan settings. To find the detectorId in the current Region, see the Settings page in the GuardDuty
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
            self._with_raw_response.update_malware_scan_settings2(
                detector_id, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> OperationsWithRawResponse:
        return self._with_raw_response


class AsyncOperations:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncOperationsWithRawResponse(client, server, auth)

    async def get_coverage_statistics2(
        self,
        detector_id: str,
        *,
        body: DetectorCoverageStatisticsRequest | DetectorCoverageStatisticsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetCoverageStatisticsResponse:
        """Retrieves aggregated statistics for your account. If you are a GuardDuty administrator, you can retrieve the
        statistics for all the resources associated with the active member accounts in your organization who have
        enabled Runtime Monitoring and have the GuardDuty security agent running on their resources.

        Args:
            detector_id: The unique ID of the GuardDuty detector. To find the detectorId in the current Region, see the
                Settings page in the GuardDuty console, or run the ListDetectors API.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException InternalServerErrorException ``error`` is ``BadRequestException |
                InternalServerErrorException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_coverage_statistics2(
                detector_id, body=body, request_options=request_options
            ),
        )

    async def get_malware_scan_settings2(
        self, detector_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetMalwareScanSettingsResponse:
        """Returns the details of the malware scan settings. There might be regional differences because some data
        sources might not be available in all the Amazon Web Services Regions where GuardDuty is presently supported.
        For more information, see Regions and endpoints.

        Args:
            detector_id: The unique ID of the detector that is associated with this scan. To find the detectorId in the
                current Region, see the Settings page in the GuardDuty console, or run the ListDetectors API.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException InternalServerErrorException ``error`` is ``BadRequestException |
                InternalServerErrorException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_malware_scan_settings2(detector_id, request_options=request_options)
        )

    async def get_organization_statistics(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetOrganizationStatisticsResponse:
        """Retrieves how many active member accounts have each feature enabled within GuardDuty. Only a delegated
        GuardDuty administrator of an organization can run this API. When you create a new organization, it might take
        up to 24 hours to generate the statistics for the entire organization.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException InternalServerErrorException ``error`` is ``BadRequestException |
                InternalServerErrorException | RawError``."""
        return unwrap(await self._with_raw_response.get_organization_statistics(request_options=request_options))

    async def get_remaining_free_trial_days2(
        self,
        detector_id: str,
        *,
        body: DetectorFreeTrialDaysRemainingRequest | DetectorFreeTrialDaysRemainingRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetRemainingFreeTrialDaysResponse:
        """Provides the number of days left for each data source used in the free trial period.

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
            await self._with_raw_response.get_remaining_free_trial_days2(
                detector_id, body=body, request_options=request_options
            ),
        )

    async def get_usage_statistics2(
        self,
        detector_id: str,
        *,
        body: DetectorUsageStatisticsRequest | DetectorUsageStatisticsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetUsageStatisticsResponse:
        """Lists Amazon GuardDuty usage statistics over the last 30 days for the specified detector ID. For newly
        enabled detectors or data sources, the cost returned will include only the usage so far under 30 days. This may
        differ from the cost metrics in the console, which project usage over 30 days to provide a monthly cost
        estimate. For more information, see Understanding How Usage Costs are Calculated.

        Args:
            detector_id: The ID of the detector that specifies the GuardDuty service whose usage statistics you want to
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
            await self._with_raw_response.get_usage_statistics2(detector_id, body=body, request_options=request_options)
        )

    async def list_coverage2(
        self,
        detector_id: str,
        *,
        body: DetectorCoverageRequest | DetectorCoverageRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListCoverageResponse:
        """Lists coverage details for your GuardDuty account. If you're a GuardDuty administrator, you can retrieve all
        resources associated with the active member accounts in your organization. Make sure the accounts have Runtime
        Monitoring enabled and GuardDuty agent running on their resources.

        Args:
            detector_id: The unique ID of the detector whose coverage details you want to retrieve. To find the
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
            await self._with_raw_response.list_coverage2(detector_id, body=body, request_options=request_options)
        )

    async def send_object_malware_scan(
        self,
        *,
        body: ObjectMalwareScanSendRequest | ObjectMalwareScanSendRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Initiates a malware scan for a specific S3 object. This API allows you to perform on-demand malware scanning
        of individual objects in S3 buckets that have Malware Protection for S3 enabled. When you use this API, the
        Amazon Web Services service terms for GuardDuty Malware Protection apply. For more information, see Amazon Web
        Services service terms for GuardDuty Malware Protection.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException BadRequestException InternalServerErrorException ``error`` is
                ``BadRequestException | AccessDeniedException | InternalServerErrorException | RawError``."""
        return unwrap(
            await self._with_raw_response.send_object_malware_scan(body=body, request_options=request_options)
        )

    async def update_malware_scan_settings2(
        self,
        detector_id: str,
        *,
        body: GetMalwareScanSettingsResponse | GetMalwareScanSettingsResponseDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Updates the malware scan settings. There might be regional differences because some data sources might not be
        available in all the Amazon Web Services Regions where GuardDuty is presently supported. For more information,
        see Regions and endpoints.

        Args:
            detector_id: The unique ID of the detector that specifies the GuardDuty service where you want to update
                scan settings. To find the detectorId in the current Region, see the Settings page in the GuardDuty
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
            await self._with_raw_response.update_malware_scan_settings2(
                detector_id, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncOperationsWithRawResponse:
        return self._with_raw_response


class OperationsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def get_coverage_statistics2(
        self,
        detector_id: str,
        *,
        body: DetectorCoverageStatisticsRequest | DetectorCoverageStatisticsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetCoverageStatisticsResponse, GetCoverageStatistics2ErrorBody]:
        """Retrieves aggregated statistics for your account. If you are a GuardDuty administrator, you can retrieve the
        statistics for all the resources associated with the active member accounts in your organization who have
        enabled Runtime Monitoring and have the GuardDuty security agent running on their resources.

        Args:
            detector_id: The unique ID of the GuardDuty detector. To find the detectorId in the current Region, see the
                Settings page in the GuardDuty console, or run the ListDetectors API.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/detector/{DetectorId}/coverage/statistics"),
            path_params=[param[str]("DetectorId", detector_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DetectorCoverageStatisticsRequest | DetectorCoverageStatisticsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetCoverageStatisticsResponse],
            error_mapper=get_coverage_statistics2_error_mapper,
            request_options=request_options,
        )

    def get_malware_scan_settings2(
        self, detector_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetMalwareScanSettingsResponse, GetMalwareScanSettings2ErrorBody]:
        """Returns the details of the malware scan settings. There might be regional differences because some data
        sources might not be available in all the Amazon Web Services Regions where GuardDuty is presently supported.
        For more information, see Regions and endpoints.

        Args:
            detector_id: The unique ID of the detector that is associated with this scan. To find the detectorId in the
                current Region, see the Settings page in the GuardDuty console, or run the ListDetectors API.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/detector/{DetectorId}/malware-scan-settings"),
            path_params=[param[str]("DetectorId", detector_id)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetMalwareScanSettingsResponse],
            error_mapper=get_malware_scan_settings2_error_mapper,
            request_options=request_options,
        )

    def get_organization_statistics(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetOrganizationStatisticsResponse, GetOrganizationStatisticsErrorBody]:
        """Retrieves how many active member accounts have each feature enabled within GuardDuty. Only a delegated
        GuardDuty administrator of an organization can run this API. When you create a new organization, it might take
        up to 24 hours to generate the statistics for the entire organization.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/organization/statistics"),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetOrganizationStatisticsResponse],
            error_mapper=get_organization_statistics_error_mapper,
            request_options=request_options,
        )

    def get_remaining_free_trial_days2(
        self,
        detector_id: str,
        *,
        body: DetectorFreeTrialDaysRemainingRequest | DetectorFreeTrialDaysRemainingRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetRemainingFreeTrialDaysResponse, GetRemainingFreeTrialDays2ErrorBody]:
        """Provides the number of days left for each data source used in the free trial period.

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
            url_template=self._server.default("/detector/{DetectorId}/freeTrial/daysRemaining"),
            path_params=[param[str]("DetectorId", detector_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DetectorFreeTrialDaysRemainingRequest | DetectorFreeTrialDaysRemainingRequestDict | None](
                body
            ),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetRemainingFreeTrialDaysResponse],
            error_mapper=get_remaining_free_trial_days2_error_mapper,
            request_options=request_options,
        )

    def get_usage_statistics2(
        self,
        detector_id: str,
        *,
        body: DetectorUsageStatisticsRequest | DetectorUsageStatisticsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetUsageStatisticsResponse, GetUsageStatistics2ErrorBody]:
        """Lists Amazon GuardDuty usage statistics over the last 30 days for the specified detector ID. For newly
        enabled detectors or data sources, the cost returned will include only the usage so far under 30 days. This may
        differ from the cost metrics in the console, which project usage over 30 days to provide a monthly cost
        estimate. For more information, see Understanding How Usage Costs are Calculated.

        Args:
            detector_id: The ID of the detector that specifies the GuardDuty service whose usage statistics you want to
                retrieve. To find the detectorId in the current Region, see the Settings page in the GuardDuty console,
                or run the ListDetectors API.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/detector/{DetectorId}/usage/statistics"),
            path_params=[param[str]("DetectorId", detector_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DetectorUsageStatisticsRequest | DetectorUsageStatisticsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetUsageStatisticsResponse],
            error_mapper=get_usage_statistics2_error_mapper,
            request_options=request_options,
        )

    def list_coverage2(
        self,
        detector_id: str,
        *,
        body: DetectorCoverageRequest | DetectorCoverageRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListCoverageResponse, ListCoverage2ErrorBody]:
        """Lists coverage details for your GuardDuty account. If you're a GuardDuty administrator, you can retrieve all
        resources associated with the active member accounts in your organization. Make sure the accounts have Runtime
        Monitoring enabled and GuardDuty agent running on their resources.

        Args:
            detector_id: The unique ID of the detector whose coverage details you want to retrieve. To find the
                detectorId in the current Region, see the Settings page in the GuardDuty console, or run the
                ListDetectors API.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/detector/{DetectorId}/coverage"),
            path_params=[param[str]("DetectorId", detector_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DetectorCoverageRequest | DetectorCoverageRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListCoverageResponse],
            error_mapper=list_coverage2_error_mapper,
            request_options=request_options,
        )

    def send_object_malware_scan(
        self,
        *,
        body: ObjectMalwareScanSendRequest | ObjectMalwareScanSendRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], SendObjectMalwareScanErrorBody]:
        """Initiates a malware scan for a specific S3 object. This API allows you to perform on-demand malware scanning
        of individual objects in S3 buckets that have Malware Protection for S3 enabled. When you use this API, the
        Amazon Web Services service terms for GuardDuty Malware Protection apply. For more information, see Amazon Web
        Services service terms for GuardDuty Malware Protection.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/object-malware-scan/send"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ObjectMalwareScanSendRequest | ObjectMalwareScanSendRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=send_object_malware_scan_error_mapper,
            request_options=request_options,
        )

    def update_malware_scan_settings2(
        self,
        detector_id: str,
        *,
        body: GetMalwareScanSettingsResponse | GetMalwareScanSettingsResponseDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UpdateMalwareScanSettings2ErrorBody]:
        """Updates the malware scan settings. There might be regional differences because some data sources might not be
        available in all the Amazon Web Services Regions where GuardDuty is presently supported. For more information,
        see Regions and endpoints.

        Args:
            detector_id: The unique ID of the detector that specifies the GuardDuty service where you want to update
                scan settings. To find the detectorId in the current Region, see the Settings page in the GuardDuty
                console, or run the ListDetectors API.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/detector/{DetectorId}/malware-scan-settings"),
            path_params=[param[str]("DetectorId", detector_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[GetMalwareScanSettingsResponse | GetMalwareScanSettingsResponseDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=update_malware_scan_settings2_error_mapper,
            request_options=request_options,
        )


class AsyncOperationsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def get_coverage_statistics2(
        self,
        detector_id: str,
        *,
        body: DetectorCoverageStatisticsRequest | DetectorCoverageStatisticsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetCoverageStatisticsResponse, GetCoverageStatistics2ErrorBody]:
        """Retrieves aggregated statistics for your account. If you are a GuardDuty administrator, you can retrieve the
        statistics for all the resources associated with the active member accounts in your organization who have
        enabled Runtime Monitoring and have the GuardDuty security agent running on their resources.

        Args:
            detector_id: The unique ID of the GuardDuty detector. To find the detectorId in the current Region, see the
                Settings page in the GuardDuty console, or run the ListDetectors API.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/detector/{DetectorId}/coverage/statistics"),
            path_params=[param[str]("DetectorId", detector_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DetectorCoverageStatisticsRequest | DetectorCoverageStatisticsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetCoverageStatisticsResponse],
            error_mapper=get_coverage_statistics2_error_mapper,
            request_options=request_options,
        )

    async def get_malware_scan_settings2(
        self, detector_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetMalwareScanSettingsResponse, GetMalwareScanSettings2ErrorBody]:
        """Returns the details of the malware scan settings. There might be regional differences because some data
        sources might not be available in all the Amazon Web Services Regions where GuardDuty is presently supported.
        For more information, see Regions and endpoints.

        Args:
            detector_id: The unique ID of the detector that is associated with this scan. To find the detectorId in the
                current Region, see the Settings page in the GuardDuty console, or run the ListDetectors API.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/detector/{DetectorId}/malware-scan-settings"),
            path_params=[param[str]("DetectorId", detector_id)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetMalwareScanSettingsResponse],
            error_mapper=get_malware_scan_settings2_error_mapper,
            request_options=request_options,
        )

    async def get_organization_statistics(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetOrganizationStatisticsResponse, GetOrganizationStatisticsErrorBody]:
        """Retrieves how many active member accounts have each feature enabled within GuardDuty. Only a delegated
        GuardDuty administrator of an organization can run this API. When you create a new organization, it might take
        up to 24 hours to generate the statistics for the entire organization.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/organization/statistics"),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetOrganizationStatisticsResponse],
            error_mapper=get_organization_statistics_error_mapper,
            request_options=request_options,
        )

    async def get_remaining_free_trial_days2(
        self,
        detector_id: str,
        *,
        body: DetectorFreeTrialDaysRemainingRequest | DetectorFreeTrialDaysRemainingRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetRemainingFreeTrialDaysResponse, GetRemainingFreeTrialDays2ErrorBody]:
        """Provides the number of days left for each data source used in the free trial period.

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
            url_template=self._server.default("/detector/{DetectorId}/freeTrial/daysRemaining"),
            path_params=[param[str]("DetectorId", detector_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DetectorFreeTrialDaysRemainingRequest | DetectorFreeTrialDaysRemainingRequestDict | None](
                body
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetRemainingFreeTrialDaysResponse],
            error_mapper=get_remaining_free_trial_days2_error_mapper,
            request_options=request_options,
        )

    async def get_usage_statistics2(
        self,
        detector_id: str,
        *,
        body: DetectorUsageStatisticsRequest | DetectorUsageStatisticsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetUsageStatisticsResponse, GetUsageStatistics2ErrorBody]:
        """Lists Amazon GuardDuty usage statistics over the last 30 days for the specified detector ID. For newly
        enabled detectors or data sources, the cost returned will include only the usage so far under 30 days. This may
        differ from the cost metrics in the console, which project usage over 30 days to provide a monthly cost
        estimate. For more information, see Understanding How Usage Costs are Calculated.

        Args:
            detector_id: The ID of the detector that specifies the GuardDuty service whose usage statistics you want to
                retrieve. To find the detectorId in the current Region, see the Settings page in the GuardDuty console,
                or run the ListDetectors API.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/detector/{DetectorId}/usage/statistics"),
            path_params=[param[str]("DetectorId", detector_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DetectorUsageStatisticsRequest | DetectorUsageStatisticsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetUsageStatisticsResponse],
            error_mapper=get_usage_statistics2_error_mapper,
            request_options=request_options,
        )

    async def list_coverage2(
        self,
        detector_id: str,
        *,
        body: DetectorCoverageRequest | DetectorCoverageRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListCoverageResponse, ListCoverage2ErrorBody]:
        """Lists coverage details for your GuardDuty account. If you're a GuardDuty administrator, you can retrieve all
        resources associated with the active member accounts in your organization. Make sure the accounts have Runtime
        Monitoring enabled and GuardDuty agent running on their resources.

        Args:
            detector_id: The unique ID of the detector whose coverage details you want to retrieve. To find the
                detectorId in the current Region, see the Settings page in the GuardDuty console, or run the
                ListDetectors API.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/detector/{DetectorId}/coverage"),
            path_params=[param[str]("DetectorId", detector_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DetectorCoverageRequest | DetectorCoverageRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListCoverageResponse],
            error_mapper=list_coverage2_error_mapper,
            request_options=request_options,
        )

    async def send_object_malware_scan(
        self,
        *,
        body: ObjectMalwareScanSendRequest | ObjectMalwareScanSendRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], SendObjectMalwareScanErrorBody]:
        """Initiates a malware scan for a specific S3 object. This API allows you to perform on-demand malware scanning
        of individual objects in S3 buckets that have Malware Protection for S3 enabled. When you use this API, the
        Amazon Web Services service terms for GuardDuty Malware Protection apply. For more information, see Amazon Web
        Services service terms for GuardDuty Malware Protection.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/object-malware-scan/send"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ObjectMalwareScanSendRequest | ObjectMalwareScanSendRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=send_object_malware_scan_error_mapper,
            request_options=request_options,
        )

    async def update_malware_scan_settings2(
        self,
        detector_id: str,
        *,
        body: GetMalwareScanSettingsResponse | GetMalwareScanSettingsResponseDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UpdateMalwareScanSettings2ErrorBody]:
        """Updates the malware scan settings. There might be regional differences because some data sources might not be
        available in all the Amazon Web Services Regions where GuardDuty is presently supported. For more information,
        see Regions and endpoints.

        Args:
            detector_id: The unique ID of the detector that specifies the GuardDuty service where you want to update
                scan settings. To find the detectorId in the current Region, see the Settings page in the GuardDuty
                console, or run the ListDetectors API.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/detector/{DetectorId}/malware-scan-settings"),
            path_params=[param[str]("DetectorId", detector_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[GetMalwareScanSettingsResponse | GetMalwareScanSettingsResponseDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=update_malware_scan_settings2_error_mapper,
            request_options=request_options,
        )
