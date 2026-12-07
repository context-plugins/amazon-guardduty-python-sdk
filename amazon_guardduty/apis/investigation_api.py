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
from ..errors.create_investigation_error import CreateInvestigationErrorBody, create_investigation_error_mapper
from ..errors.get_investigation_error import GetInvestigationErrorBody, get_investigation_error_mapper
from ..errors.list_investigations_error import ListInvestigationsErrorBody, list_investigations_error_mapper
from ..models.create_investigation_response import CreateInvestigationResponse
from ..models.detector_investigation_list_request import (
    DetectorInvestigationListRequest,
    DetectorInvestigationListRequestDict,
)
from ..models.detector_investigation_request import DetectorInvestigationRequest, DetectorInvestigationRequestDict
from ..models.get_investigation_response import GetInvestigationResponse
from ..models.list_investigations_response import ListInvestigationsResponse
from ..server.server import Server


class InvestigationApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = InvestigationApiWithRawResponse(client, server, auth)

    def create_investigation(
        self,
        detector_id: str,
        *,
        body: DetectorInvestigationRequest | DetectorInvestigationRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateInvestigationResponse:
        """This API is currently available as a preview. During the preview, you can initiate up to 10 investigations
        per account per day, with a total limit of 100 investigations per account. This feature is available in the
        following Amazon Web Services Regions: US East (N. Virginia), US East (Ohio), US West (Oregon), Canada
        (Central), Europe (Frankfurt), Europe (Ireland), Europe (London), Europe (Paris), Europe (Stockholm), and Asia
        Pacific (Tokyo). Initiates a GuardDuty investigation that automatically analyzes security findings, correlates
        related activity, performs account-level analysis, and produces a structured investigation summary with
        recommended next steps. Only the administrator account can create an investigation. Member accounts don't have
        permission to create investigations from their accounts. To use this operation, the AI_ANALYST feature must be
        enabled on your detector. This feature uses Amazon Bedrock models that leverage Cross-Region Inference (CRIS),
        which automatically selects the optimal Amazon Web Services Region within your geography to process the
        investigation analysis and generate the investigation report. This maximizes available compute resources, model
        availab

        Args:
            detector_id: The unique ID of the GuardDuty detector for the account in which the investigation is created.
                To find the detectorId in the current Region, see the Settings page in the GuardDuty console, or run the
                ListDetectors API.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException BadRequestException InternalServerErrorException ``error`` is
                ``BadRequestException | AccessDeniedException | InternalServerErrorException | RawError``."""
        return unwrap(
            self._with_raw_response.create_investigation(detector_id, body=body, request_options=request_options)
        )

    def get_investigation(
        self, detector_id: str, investigation_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetInvestigationResponse:
        """This API is currently available as a preview. This feature is available in the following Amazon Web Services
        Regions: US East (N. Virginia), US East (Ohio), US West (Oregon), Canada (Central), Europe (Frankfurt), Europe
        (Ireland), Europe (London), Europe (Paris), Europe (Stockholm), and Asia Pacific (Tokyo). Retrieves the results
        and status of a specific GuardDuty investigation. An administrator account can retrieve any investigation within
        the organization. Member accounts can only retrieve investigations that belong to them.

        Args:
            detector_id: The unique ID of the GuardDuty detector associated with the investigation. To find the
                detectorId in the current Region, see the Settings page in the GuardDuty console, or run the
                ListDetectors API.
            investigation_id: The unique identifier of the investigation to retrieve.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException BadRequestException InternalServerErrorException ResourceNotFoundException
                ``error`` is ``BadRequestException | AccessDeniedException | ResourceNotFoundException |
                InternalServerErrorException | RawError``."""
        return unwrap(
            self._with_raw_response.get_investigation(detector_id, investigation_id, request_options=request_options)
        )

    def list_investigations(
        self,
        detector_id: str,
        *,
        body: DetectorInvestigationListRequest | DetectorInvestigationListRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListInvestigationsResponse:
        """This API is currently available as a preview. This feature is available in the following Amazon Web Services
        Regions: US East (N. Virginia), US East (Ohio), US West (Oregon), Canada (Central), Europe (Frankfurt), Europe
        (Ireland), Europe (London), Europe (Paris), Europe (Stockholm), and Asia Pacific (Tokyo). Returns a list of
        investigations associated with the specified GuardDuty detector. An administrator account sees all
        investigations across the organization. Member accounts see only the investigations that belong to them.

        Args:
            detector_id: The unique ID of the GuardDuty detector whose investigations you want to list. To find the
                detectorId in the current Region, see the Settings page in the GuardDuty console, or run the
                ListDetectors API.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException BadRequestException InternalServerErrorException ``error`` is
                ``BadRequestException | AccessDeniedException | InternalServerErrorException | RawError``."""
        return unwrap(
            self._with_raw_response.list_investigations(detector_id, body=body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> InvestigationApiWithRawResponse:
        return self._with_raw_response


class AsyncInvestigationApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncInvestigationApiWithRawResponse(client, server, auth)

    async def create_investigation(
        self,
        detector_id: str,
        *,
        body: DetectorInvestigationRequest | DetectorInvestigationRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateInvestigationResponse:
        """This API is currently available as a preview. During the preview, you can initiate up to 10 investigations
        per account per day, with a total limit of 100 investigations per account. This feature is available in the
        following Amazon Web Services Regions: US East (N. Virginia), US East (Ohio), US West (Oregon), Canada
        (Central), Europe (Frankfurt), Europe (Ireland), Europe (London), Europe (Paris), Europe (Stockholm), and Asia
        Pacific (Tokyo). Initiates a GuardDuty investigation that automatically analyzes security findings, correlates
        related activity, performs account-level analysis, and produces a structured investigation summary with
        recommended next steps. Only the administrator account can create an investigation. Member accounts don't have
        permission to create investigations from their accounts. To use this operation, the AI_ANALYST feature must be
        enabled on your detector. This feature uses Amazon Bedrock models that leverage Cross-Region Inference (CRIS),
        which automatically selects the optimal Amazon Web Services Region within your geography to process the
        investigation analysis and generate the investigation report. This maximizes available compute resources, model
        availab

        Args:
            detector_id: The unique ID of the GuardDuty detector for the account in which the investigation is created.
                To find the detectorId in the current Region, see the Settings page in the GuardDuty console, or run the
                ListDetectors API.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException BadRequestException InternalServerErrorException ``error`` is
                ``BadRequestException | AccessDeniedException | InternalServerErrorException | RawError``."""
        return unwrap(
            await self._with_raw_response.create_investigation(detector_id, body=body, request_options=request_options)
        )

    async def get_investigation(
        self, detector_id: str, investigation_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetInvestigationResponse:
        """This API is currently available as a preview. This feature is available in the following Amazon Web Services
        Regions: US East (N. Virginia), US East (Ohio), US West (Oregon), Canada (Central), Europe (Frankfurt), Europe
        (Ireland), Europe (London), Europe (Paris), Europe (Stockholm), and Asia Pacific (Tokyo). Retrieves the results
        and status of a specific GuardDuty investigation. An administrator account can retrieve any investigation within
        the organization. Member accounts can only retrieve investigations that belong to them.

        Args:
            detector_id: The unique ID of the GuardDuty detector associated with the investigation. To find the
                detectorId in the current Region, see the Settings page in the GuardDuty console, or run the
                ListDetectors API.
            investigation_id: The unique identifier of the investigation to retrieve.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException BadRequestException InternalServerErrorException ResourceNotFoundException
                ``error`` is ``BadRequestException | AccessDeniedException | ResourceNotFoundException |
                InternalServerErrorException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_investigation(
                detector_id, investigation_id, request_options=request_options
            ),
        )

    async def list_investigations(
        self,
        detector_id: str,
        *,
        body: DetectorInvestigationListRequest | DetectorInvestigationListRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListInvestigationsResponse:
        """This API is currently available as a preview. This feature is available in the following Amazon Web Services
        Regions: US East (N. Virginia), US East (Ohio), US West (Oregon), Canada (Central), Europe (Frankfurt), Europe
        (Ireland), Europe (London), Europe (Paris), Europe (Stockholm), and Asia Pacific (Tokyo). Returns a list of
        investigations associated with the specified GuardDuty detector. An administrator account sees all
        investigations across the organization. Member accounts see only the investigations that belong to them.

        Args:
            detector_id: The unique ID of the GuardDuty detector whose investigations you want to list. To find the
                detectorId in the current Region, see the Settings page in the GuardDuty console, or run the
                ListDetectors API.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException BadRequestException InternalServerErrorException ``error`` is
                ``BadRequestException | AccessDeniedException | InternalServerErrorException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_investigations(detector_id, body=body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncInvestigationApiWithRawResponse:
        return self._with_raw_response


class InvestigationApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_investigation(
        self,
        detector_id: str,
        *,
        body: DetectorInvestigationRequest | DetectorInvestigationRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateInvestigationResponse, CreateInvestigationErrorBody]:
        """This API is currently available as a preview. During the preview, you can initiate up to 10 investigations
        per account per day, with a total limit of 100 investigations per account. This feature is available in the
        following Amazon Web Services Regions: US East (N. Virginia), US East (Ohio), US West (Oregon), Canada
        (Central), Europe (Frankfurt), Europe (Ireland), Europe (London), Europe (Paris), Europe (Stockholm), and Asia
        Pacific (Tokyo). Initiates a GuardDuty investigation that automatically analyzes security findings, correlates
        related activity, performs account-level analysis, and produces a structured investigation summary with
        recommended next steps. Only the administrator account can create an investigation. Member accounts don't have
        permission to create investigations from their accounts. To use this operation, the AI_ANALYST feature must be
        enabled on your detector. This feature uses Amazon Bedrock models that leverage Cross-Region Inference (CRIS),
        which automatically selects the optimal Amazon Web Services Region within your geography to process the
        investigation analysis and generate the investigation report. This maximizes available compute resources, model
        availab

        Args:
            detector_id: The unique ID of the GuardDuty detector for the account in which the investigation is created.
                To find the detectorId in the current Region, see the Settings page in the GuardDuty console, or run the
                ListDetectors API.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/detector/{DetectorId}/investigation"),
            path_params=[param[str]("DetectorId", detector_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DetectorInvestigationRequest | DetectorInvestigationRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateInvestigationResponse],
            error_mapper=create_investigation_error_mapper,
            request_options=request_options,
        )

    def get_investigation(
        self, detector_id: str, investigation_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetInvestigationResponse, GetInvestigationErrorBody]:
        """This API is currently available as a preview. This feature is available in the following Amazon Web Services
        Regions: US East (N. Virginia), US East (Ohio), US West (Oregon), Canada (Central), Europe (Frankfurt), Europe
        (Ireland), Europe (London), Europe (Paris), Europe (Stockholm), and Asia Pacific (Tokyo). Retrieves the results
        and status of a specific GuardDuty investigation. An administrator account can retrieve any investigation within
        the organization. Member accounts can only retrieve investigations that belong to them.

        Args:
            detector_id: The unique ID of the GuardDuty detector associated with the investigation. To find the
                detectorId in the current Region, see the Settings page in the GuardDuty console, or run the
                ListDetectors API.
            investigation_id: The unique identifier of the investigation to retrieve.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/detector/{DetectorId}/investigation/{InvestigationId}"),
            path_params=[param[str]("DetectorId", detector_id), param[str]("InvestigationId", investigation_id)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetInvestigationResponse],
            error_mapper=get_investigation_error_mapper,
            request_options=request_options,
        )

    def list_investigations(
        self,
        detector_id: str,
        *,
        body: DetectorInvestigationListRequest | DetectorInvestigationListRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListInvestigationsResponse, ListInvestigationsErrorBody]:
        """This API is currently available as a preview. This feature is available in the following Amazon Web Services
        Regions: US East (N. Virginia), US East (Ohio), US West (Oregon), Canada (Central), Europe (Frankfurt), Europe
        (Ireland), Europe (London), Europe (Paris), Europe (Stockholm), and Asia Pacific (Tokyo). Returns a list of
        investigations associated with the specified GuardDuty detector. An administrator account sees all
        investigations across the organization. Member accounts see only the investigations that belong to them.

        Args:
            detector_id: The unique ID of the GuardDuty detector whose investigations you want to list. To find the
                detectorId in the current Region, see the Settings page in the GuardDuty console, or run the
                ListDetectors API.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/detector/{DetectorId}/investigation/list"),
            path_params=[param[str]("DetectorId", detector_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DetectorInvestigationListRequest | DetectorInvestigationListRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListInvestigationsResponse],
            error_mapper=list_investigations_error_mapper,
            request_options=request_options,
        )


class AsyncInvestigationApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_investigation(
        self,
        detector_id: str,
        *,
        body: DetectorInvestigationRequest | DetectorInvestigationRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateInvestigationResponse, CreateInvestigationErrorBody]:
        """This API is currently available as a preview. During the preview, you can initiate up to 10 investigations
        per account per day, with a total limit of 100 investigations per account. This feature is available in the
        following Amazon Web Services Regions: US East (N. Virginia), US East (Ohio), US West (Oregon), Canada
        (Central), Europe (Frankfurt), Europe (Ireland), Europe (London), Europe (Paris), Europe (Stockholm), and Asia
        Pacific (Tokyo). Initiates a GuardDuty investigation that automatically analyzes security findings, correlates
        related activity, performs account-level analysis, and produces a structured investigation summary with
        recommended next steps. Only the administrator account can create an investigation. Member accounts don't have
        permission to create investigations from their accounts. To use this operation, the AI_ANALYST feature must be
        enabled on your detector. This feature uses Amazon Bedrock models that leverage Cross-Region Inference (CRIS),
        which automatically selects the optimal Amazon Web Services Region within your geography to process the
        investigation analysis and generate the investigation report. This maximizes available compute resources, model
        availab

        Args:
            detector_id: The unique ID of the GuardDuty detector for the account in which the investigation is created.
                To find the detectorId in the current Region, see the Settings page in the GuardDuty console, or run the
                ListDetectors API.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/detector/{DetectorId}/investigation"),
            path_params=[param[str]("DetectorId", detector_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DetectorInvestigationRequest | DetectorInvestigationRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateInvestigationResponse],
            error_mapper=create_investigation_error_mapper,
            request_options=request_options,
        )

    async def get_investigation(
        self, detector_id: str, investigation_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetInvestigationResponse, GetInvestigationErrorBody]:
        """This API is currently available as a preview. This feature is available in the following Amazon Web Services
        Regions: US East (N. Virginia), US East (Ohio), US West (Oregon), Canada (Central), Europe (Frankfurt), Europe
        (Ireland), Europe (London), Europe (Paris), Europe (Stockholm), and Asia Pacific (Tokyo). Retrieves the results
        and status of a specific GuardDuty investigation. An administrator account can retrieve any investigation within
        the organization. Member accounts can only retrieve investigations that belong to them.

        Args:
            detector_id: The unique ID of the GuardDuty detector associated with the investigation. To find the
                detectorId in the current Region, see the Settings page in the GuardDuty console, or run the
                ListDetectors API.
            investigation_id: The unique identifier of the investigation to retrieve.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/detector/{DetectorId}/investigation/{InvestigationId}"),
            path_params=[param[str]("DetectorId", detector_id), param[str]("InvestigationId", investigation_id)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetInvestigationResponse],
            error_mapper=get_investigation_error_mapper,
            request_options=request_options,
        )

    async def list_investigations(
        self,
        detector_id: str,
        *,
        body: DetectorInvestigationListRequest | DetectorInvestigationListRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListInvestigationsResponse, ListInvestigationsErrorBody]:
        """This API is currently available as a preview. This feature is available in the following Amazon Web Services
        Regions: US East (N. Virginia), US East (Ohio), US West (Oregon), Canada (Central), Europe (Frankfurt), Europe
        (Ireland), Europe (London), Europe (Paris), Europe (Stockholm), and Asia Pacific (Tokyo). Returns a list of
        investigations associated with the specified GuardDuty detector. An administrator account sees all
        investigations across the organization. Member accounts see only the investigations that belong to them.

        Args:
            detector_id: The unique ID of the GuardDuty detector whose investigations you want to list. To find the
                detectorId in the current Region, see the Settings page in the GuardDuty console, or run the
                ListDetectors API.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/detector/{DetectorId}/investigation/list"),
            path_params=[param[str]("DetectorId", detector_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DetectorInvestigationListRequest | DetectorInvestigationListRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListInvestigationsResponse],
            error_mapper=list_investigations_error_mapper,
            request_options=request_options,
        )
