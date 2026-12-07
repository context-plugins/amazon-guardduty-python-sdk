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
from ..errors.create_ip_set2_error import CreateIpSet2ErrorBody, create_ip_set2_error_mapper
from ..errors.delete_ip_set2_error import DeleteIpSet2ErrorBody, delete_ip_set2_error_mapper
from ..errors.get_ip_set2_error import GetIpSet2ErrorBody, get_ip_set2_error_mapper
from ..errors.list_ip_sets2_error import ListIpSets2ErrorBody, list_ip_sets2_error_mapper
from ..errors.update_ip_set2_error import UpdateIpSet2ErrorBody, update_ip_set2_error_mapper
from ..models.create_ip_set_response import CreateIpSetResponse
from ..models.detector_ipset_request import DetectorIpsetRequest, DetectorIpsetRequestDict
from ..models.detector_ipset_request_update_ip_set import (
    DetectorIpsetRequestUpdateIpSet,
    DetectorIpsetRequestUpdateIpSetDict,
)
from ..models.get_ip_set_response import GetIpSetResponse
from ..models.list_ip_sets_response import ListIpSetsResponse
from ..server.server import Server


class Ipset:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = IpsetWithRawResponse(client, server, auth)

    def create_ip_set2(
        self,
        detector_id: str,
        *,
        body: DetectorIpsetRequest | DetectorIpsetRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateIpSetResponse:
        """Creates a new IPSet, which is called a trusted IP list in the console user interface. An IPSet is a list of
        IP addresses that are trusted for secure communication with Amazon Web Services infrastructure and applications.
        GuardDuty doesn't generate findings for IP addresses that are included in IPSets. Only users from the
        administrator account can use this operation.

        Args:
            detector_id: The unique ID of the detector of the GuardDuty account for which you want to create an IPSet.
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
        return unwrap(self._with_raw_response.create_ip_set2(detector_id, body=body, request_options=request_options))

    def delete_ip_set2(
        self, detector_id: str, ip_set_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Deletes the IPSet specified by the ipSetId. IPSets are called trusted IP lists in the console user interface.

        Args:
            detector_id: The unique ID of the detector associated with the IPSet. To find the detectorId in the current
                Region, see the Settings page in the GuardDuty console, or run the ListDetectors API.
            ip_set_id: The unique ID of the IPSet to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException InternalServerErrorException ``error`` is ``BadRequestException |
                InternalServerErrorException | RawError``."""
        return unwrap(self._with_raw_response.delete_ip_set2(detector_id, ip_set_id, request_options=request_options))

    def get_ip_set2(
        self, detector_id: str, ip_set_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetIpSetResponse:
        """Retrieves the IPSet specified by the ipSetId.

        Args:
            detector_id: The unique ID of the detector that is associated with the IPSet. To find the detectorId in the
                current Region, see the Settings page in the GuardDuty console, or run the ListDetectors API.
            ip_set_id: The unique ID of the IPSet to retrieve.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException InternalServerErrorException ``error`` is ``BadRequestException |
                InternalServerErrorException | RawError``."""
        return unwrap(self._with_raw_response.get_ip_set2(detector_id, ip_set_id, request_options=request_options))

    def list_ip_sets2(
        self,
        detector_id: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListIpSetsResponse:
        """Lists the IPSets of the GuardDuty service specified by the detector ID. If you use this operation from a
        member account, the IPSets returned are the IPSets from the associated administrator account.

        Args:
            detector_id: The unique ID of the detector that is associated with IPSet. To find the detectorId in the
                current Region, see the Settings page in the GuardDuty console, or run the ListDetectors API.
            max_results: You can use this parameter to indicate the maximum number of items you want in the response.
                The default value is 50. The maximum value is 50.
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
            self._with_raw_response.list_ip_sets2(
                detector_id, max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    def update_ip_set2(
        self,
        detector_id: str,
        ip_set_id: str,
        *,
        body: DetectorIpsetRequestUpdateIpSet | DetectorIpsetRequestUpdateIpSetDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Updates the IPSet specified by the IPSet ID.

        Args:
            detector_id: The detectorID that specifies the GuardDuty service whose IPSet you want to update. To find the
                detectorId in the current Region, see the Settings page in the GuardDuty console, or run the
                ListDetectors API.
            ip_set_id: The unique ID that specifies the IPSet that you want to update.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException BadRequestException InternalServerErrorException ``error`` is
                ``BadRequestException | AccessDeniedException | InternalServerErrorException | RawError``."""
        return unwrap(
            self._with_raw_response.update_ip_set2(detector_id, ip_set_id, body=body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> IpsetWithRawResponse:
        return self._with_raw_response


class AsyncIpset:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncIpsetWithRawResponse(client, server, auth)

    async def create_ip_set2(
        self,
        detector_id: str,
        *,
        body: DetectorIpsetRequest | DetectorIpsetRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateIpSetResponse:
        """Creates a new IPSet, which is called a trusted IP list in the console user interface. An IPSet is a list of
        IP addresses that are trusted for secure communication with Amazon Web Services infrastructure and applications.
        GuardDuty doesn't generate findings for IP addresses that are included in IPSets. Only users from the
        administrator account can use this operation.

        Args:
            detector_id: The unique ID of the detector of the GuardDuty account for which you want to create an IPSet.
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
            await self._with_raw_response.create_ip_set2(detector_id, body=body, request_options=request_options)
        )

    async def delete_ip_set2(
        self, detector_id: str, ip_set_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Deletes the IPSet specified by the ipSetId. IPSets are called trusted IP lists in the console user interface.

        Args:
            detector_id: The unique ID of the detector associated with the IPSet. To find the detectorId in the current
                Region, see the Settings page in the GuardDuty console, or run the ListDetectors API.
            ip_set_id: The unique ID of the IPSet to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException InternalServerErrorException ``error`` is ``BadRequestException |
                InternalServerErrorException | RawError``."""
        return unwrap(
            await self._with_raw_response.delete_ip_set2(detector_id, ip_set_id, request_options=request_options)
        )

    async def get_ip_set2(
        self, detector_id: str, ip_set_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetIpSetResponse:
        """Retrieves the IPSet specified by the ipSetId.

        Args:
            detector_id: The unique ID of the detector that is associated with the IPSet. To find the detectorId in the
                current Region, see the Settings page in the GuardDuty console, or run the ListDetectors API.
            ip_set_id: The unique ID of the IPSet to retrieve.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException InternalServerErrorException ``error`` is ``BadRequestException |
                InternalServerErrorException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_ip_set2(detector_id, ip_set_id, request_options=request_options)
        )

    async def list_ip_sets2(
        self,
        detector_id: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListIpSetsResponse:
        """Lists the IPSets of the GuardDuty service specified by the detector ID. If you use this operation from a
        member account, the IPSets returned are the IPSets from the associated administrator account.

        Args:
            detector_id: The unique ID of the detector that is associated with IPSet. To find the detectorId in the
                current Region, see the Settings page in the GuardDuty console, or run the ListDetectors API.
            max_results: You can use this parameter to indicate the maximum number of items you want in the response.
                The default value is 50. The maximum value is 50.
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
            await self._with_raw_response.list_ip_sets2(
                detector_id, max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    async def update_ip_set2(
        self,
        detector_id: str,
        ip_set_id: str,
        *,
        body: DetectorIpsetRequestUpdateIpSet | DetectorIpsetRequestUpdateIpSetDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Updates the IPSet specified by the IPSet ID.

        Args:
            detector_id: The detectorID that specifies the GuardDuty service whose IPSet you want to update. To find the
                detectorId in the current Region, see the Settings page in the GuardDuty console, or run the
                ListDetectors API.
            ip_set_id: The unique ID that specifies the IPSet that you want to update.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException BadRequestException InternalServerErrorException ``error`` is
                ``BadRequestException | AccessDeniedException | InternalServerErrorException | RawError``."""
        return unwrap(
            await self._with_raw_response.update_ip_set2(
                detector_id, ip_set_id, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncIpsetWithRawResponse:
        return self._with_raw_response


class IpsetWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_ip_set2(
        self,
        detector_id: str,
        *,
        body: DetectorIpsetRequest | DetectorIpsetRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateIpSetResponse, CreateIpSet2ErrorBody]:
        """Creates a new IPSet, which is called a trusted IP list in the console user interface. An IPSet is a list of
        IP addresses that are trusted for secure communication with Amazon Web Services infrastructure and applications.
        GuardDuty doesn't generate findings for IP addresses that are included in IPSets. Only users from the
        administrator account can use this operation.

        Args:
            detector_id: The unique ID of the detector of the GuardDuty account for which you want to create an IPSet.
                To find the detectorId in the current Region, see the Settings page in the GuardDuty console, or run the
                ListDetectors API.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/detector/{DetectorId}/ipset"),
            path_params=[param[str]("DetectorId", detector_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DetectorIpsetRequest | DetectorIpsetRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateIpSetResponse],
            error_mapper=create_ip_set2_error_mapper,
            request_options=request_options,
        )

    def delete_ip_set2(
        self, detector_id: str, ip_set_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteIpSet2ErrorBody]:
        """Deletes the IPSet specified by the ipSetId. IPSets are called trusted IP lists in the console user interface.

        Args:
            detector_id: The unique ID of the detector associated with the IPSet. To find the detectorId in the current
                Region, see the Settings page in the GuardDuty console, or run the ListDetectors API.
            ip_set_id: The unique ID of the IPSet to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/detector/{DetectorId}/ipset/{IpSetId}"),
            path_params=[param[str]("DetectorId", detector_id), param[str]("IpSetId", ip_set_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=delete_ip_set2_error_mapper,
            request_options=request_options,
        )

    def get_ip_set2(
        self, detector_id: str, ip_set_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetIpSetResponse, GetIpSet2ErrorBody]:
        """Retrieves the IPSet specified by the ipSetId.

        Args:
            detector_id: The unique ID of the detector that is associated with the IPSet. To find the detectorId in the
                current Region, see the Settings page in the GuardDuty console, or run the ListDetectors API.
            ip_set_id: The unique ID of the IPSet to retrieve.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/detector/{DetectorId}/ipset/{IpSetId}"),
            path_params=[param[str]("DetectorId", detector_id), param[str]("IpSetId", ip_set_id)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetIpSetResponse],
            error_mapper=get_ip_set2_error_mapper,
            request_options=request_options,
        )

    def list_ip_sets2(
        self,
        detector_id: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListIpSetsResponse, ListIpSets2ErrorBody]:
        """Lists the IPSets of the GuardDuty service specified by the detector ID. If you use this operation from a
        member account, the IPSets returned are the IPSets from the associated administrator account.

        Args:
            detector_id: The unique ID of the detector that is associated with IPSet. To find the detectorId in the
                current Region, see the Settings page in the GuardDuty console, or run the ListDetectors API.
            max_results: You can use this parameter to indicate the maximum number of items you want in the response.
                The default value is 50. The maximum value is 50.
            next_token: You can use this parameter when paginating results. Set the value of this parameter to null on
                your first call to the list action. For subsequent calls to the action, fill nextToken in the request
                with the value of NextToken from the previous response to continue listing data.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/detector/{DetectorId}/ipset"),
            path_params=[param[str]("DetectorId", detector_id)],
            query_params=[param[int | None]("maxResults", max_results), param[str | None]("nextToken", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListIpSetsResponse],
            error_mapper=list_ip_sets2_error_mapper,
            request_options=request_options,
        )

    def update_ip_set2(
        self,
        detector_id: str,
        ip_set_id: str,
        *,
        body: DetectorIpsetRequestUpdateIpSet | DetectorIpsetRequestUpdateIpSetDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UpdateIpSet2ErrorBody]:
        """Updates the IPSet specified by the IPSet ID.

        Args:
            detector_id: The detectorID that specifies the GuardDuty service whose IPSet you want to update. To find the
                detectorId in the current Region, see the Settings page in the GuardDuty console, or run the
                ListDetectors API.
            ip_set_id: The unique ID that specifies the IPSet that you want to update.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/detector/{DetectorId}/ipset/{IpSetId}"),
            path_params=[param[str]("DetectorId", detector_id), param[str]("IpSetId", ip_set_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DetectorIpsetRequestUpdateIpSet | DetectorIpsetRequestUpdateIpSetDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=update_ip_set2_error_mapper,
            request_options=request_options,
        )


class AsyncIpsetWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_ip_set2(
        self,
        detector_id: str,
        *,
        body: DetectorIpsetRequest | DetectorIpsetRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateIpSetResponse, CreateIpSet2ErrorBody]:
        """Creates a new IPSet, which is called a trusted IP list in the console user interface. An IPSet is a list of
        IP addresses that are trusted for secure communication with Amazon Web Services infrastructure and applications.
        GuardDuty doesn't generate findings for IP addresses that are included in IPSets. Only users from the
        administrator account can use this operation.

        Args:
            detector_id: The unique ID of the detector of the GuardDuty account for which you want to create an IPSet.
                To find the detectorId in the current Region, see the Settings page in the GuardDuty console, or run the
                ListDetectors API.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/detector/{DetectorId}/ipset"),
            path_params=[param[str]("DetectorId", detector_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DetectorIpsetRequest | DetectorIpsetRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateIpSetResponse],
            error_mapper=create_ip_set2_error_mapper,
            request_options=request_options,
        )

    async def delete_ip_set2(
        self, detector_id: str, ip_set_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteIpSet2ErrorBody]:
        """Deletes the IPSet specified by the ipSetId. IPSets are called trusted IP lists in the console user interface.

        Args:
            detector_id: The unique ID of the detector associated with the IPSet. To find the detectorId in the current
                Region, see the Settings page in the GuardDuty console, or run the ListDetectors API.
            ip_set_id: The unique ID of the IPSet to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/detector/{DetectorId}/ipset/{IpSetId}"),
            path_params=[param[str]("DetectorId", detector_id), param[str]("IpSetId", ip_set_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=delete_ip_set2_error_mapper,
            request_options=request_options,
        )

    async def get_ip_set2(
        self, detector_id: str, ip_set_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetIpSetResponse, GetIpSet2ErrorBody]:
        """Retrieves the IPSet specified by the ipSetId.

        Args:
            detector_id: The unique ID of the detector that is associated with the IPSet. To find the detectorId in the
                current Region, see the Settings page in the GuardDuty console, or run the ListDetectors API.
            ip_set_id: The unique ID of the IPSet to retrieve.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/detector/{DetectorId}/ipset/{IpSetId}"),
            path_params=[param[str]("DetectorId", detector_id), param[str]("IpSetId", ip_set_id)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetIpSetResponse],
            error_mapper=get_ip_set2_error_mapper,
            request_options=request_options,
        )

    async def list_ip_sets2(
        self,
        detector_id: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListIpSetsResponse, ListIpSets2ErrorBody]:
        """Lists the IPSets of the GuardDuty service specified by the detector ID. If you use this operation from a
        member account, the IPSets returned are the IPSets from the associated administrator account.

        Args:
            detector_id: The unique ID of the detector that is associated with IPSet. To find the detectorId in the
                current Region, see the Settings page in the GuardDuty console, or run the ListDetectors API.
            max_results: You can use this parameter to indicate the maximum number of items you want in the response.
                The default value is 50. The maximum value is 50.
            next_token: You can use this parameter when paginating results. Set the value of this parameter to null on
                your first call to the list action. For subsequent calls to the action, fill nextToken in the request
                with the value of NextToken from the previous response to continue listing data.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/detector/{DetectorId}/ipset"),
            path_params=[param[str]("DetectorId", detector_id)],
            query_params=[param[int | None]("maxResults", max_results), param[str | None]("nextToken", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListIpSetsResponse],
            error_mapper=list_ip_sets2_error_mapper,
            request_options=request_options,
        )

    async def update_ip_set2(
        self,
        detector_id: str,
        ip_set_id: str,
        *,
        body: DetectorIpsetRequestUpdateIpSet | DetectorIpsetRequestUpdateIpSetDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UpdateIpSet2ErrorBody]:
        """Updates the IPSet specified by the IPSet ID.

        Args:
            detector_id: The detectorID that specifies the GuardDuty service whose IPSet you want to update. To find the
                detectorId in the current Region, see the Settings page in the GuardDuty console, or run the
                ListDetectors API.
            ip_set_id: The unique ID that specifies the IPSet that you want to update.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/detector/{DetectorId}/ipset/{IpSetId}"),
            path_params=[param[str]("DetectorId", detector_id), param[str]("IpSetId", ip_set_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DetectorIpsetRequestUpdateIpSet | DetectorIpsetRequestUpdateIpSetDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=update_ip_set2_error_mapper,
            request_options=request_options,
        )
