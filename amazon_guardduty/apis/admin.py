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
from ..errors.describe_organization_configuration_error import (
    DescribeOrganizationConfigurationErrorBody,
    describe_organization_configuration_error_mapper,
)
from ..errors.disable_organization_admin_account_error import (
    DisableOrganizationAdminAccountErrorBody,
    disable_organization_admin_account_error_mapper,
)
from ..errors.enable_organization_admin_account_error import (
    EnableOrganizationAdminAccountErrorBody,
    enable_organization_admin_account_error_mapper,
)
from ..errors.list_organization_admin_accounts_error import (
    ListOrganizationAdminAccountsErrorBody,
    list_organization_admin_accounts_error_mapper,
)
from ..errors.update_organization_configuration_error import (
    UpdateOrganizationConfigurationErrorBody,
    update_organization_configuration_error_mapper,
)
from ..models.admin_disable_request import AdminDisableRequest, AdminDisableRequestDict
from ..models.admin_enable_request import AdminEnableRequest, AdminEnableRequestDict
from ..models.describe_organization_configuration_response import DescribeOrganizationConfigurationResponse
from ..models.detector_admin_request import DetectorAdminRequest, DetectorAdminRequestDict
from ..models.list_organization_admin_accounts_response import ListOrganizationAdminAccountsResponse
from ..server.server import Server


class Admin:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = AdminWithRawResponse(client, server, auth)

    def describe_organization_configuration(
        self,
        detector_id: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> DescribeOrganizationConfigurationResponse:
        """Returns information about the account selected as the delegated administrator for GuardDuty. There might be
        regional differences because some data sources might not be available in all the Amazon Web Services Regions
        where GuardDuty is presently supported. For more information, see Regions and endpoints.

        Args:
            detector_id: The detector ID of the delegated administrator for which you need to retrieve the information.
                To find the detectorId in the current Region, see the Settings page in the GuardDuty console, or run the
                ListDetectors API.
            max_results: You can use this parameter to indicate the maximum number of items that you want in the
                response.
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
            self._with_raw_response.describe_organization_configuration(
                detector_id, max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    def disable_organization_admin_account(
        self,
        *,
        body: AdminDisableRequest | AdminDisableRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Removes the existing GuardDuty delegated administrator of the organization. Only the organization's
        management account can run this API operation.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException InternalServerErrorException ``error`` is ``BadRequestException |
                InternalServerErrorException | RawError``."""
        return unwrap(
            self._with_raw_response.disable_organization_admin_account(body=body, request_options=request_options)
        )

    def enable_organization_admin_account(
        self,
        *,
        body: AdminEnableRequest | AdminEnableRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Designates an Amazon Web Services account within the organization as your GuardDuty delegated administrator.
        Only the organization's management account can run this API operation.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException InternalServerErrorException ``error`` is ``BadRequestException |
                InternalServerErrorException | RawError``."""
        return unwrap(
            self._with_raw_response.enable_organization_admin_account(body=body, request_options=request_options)
        )

    def list_organization_admin_accounts(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListOrganizationAdminAccountsResponse:
        """Lists the accounts designated as GuardDuty delegated administrators. Only the organization's management
        account can run this API operation.

        Args:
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
            self._with_raw_response.list_organization_admin_accounts(
                max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    def update_organization_configuration(
        self,
        detector_id: str,
        *,
        body: DetectorAdminRequest | DetectorAdminRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Configures the delegated administrator account with the provided values. You must provide a value for either
        autoEnableOrganizationMembers or autoEnable, but not both. Specifying both EKS Runtime Monitoring
        (EKS_RUNTIME_MONITORING) and Runtime Monitoring (RUNTIME_MONITORING) will cause an error. You can add only one
        of these two features because Runtime Monitoring already includes the threat detection for Amazon EKS resources.
        For more information, see Runtime Monitoring. There might be regional differences because some data sources
        might not be available in all the Amazon Web Services Regions where GuardDuty is presently supported. For more
        information, see Regions and endpoints.

        Args:
            detector_id: The ID of the detector that configures the delegated administrator. To find the detectorId in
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
            self._with_raw_response.update_organization_configuration(
                detector_id, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AdminWithRawResponse:
        return self._with_raw_response


class AsyncAdmin:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncAdminWithRawResponse(client, server, auth)

    async def describe_organization_configuration(
        self,
        detector_id: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> DescribeOrganizationConfigurationResponse:
        """Returns information about the account selected as the delegated administrator for GuardDuty. There might be
        regional differences because some data sources might not be available in all the Amazon Web Services Regions
        where GuardDuty is presently supported. For more information, see Regions and endpoints.

        Args:
            detector_id: The detector ID of the delegated administrator for which you need to retrieve the information.
                To find the detectorId in the current Region, see the Settings page in the GuardDuty console, or run the
                ListDetectors API.
            max_results: You can use this parameter to indicate the maximum number of items that you want in the
                response.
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
            await self._with_raw_response.describe_organization_configuration(
                detector_id, max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    async def disable_organization_admin_account(
        self,
        *,
        body: AdminDisableRequest | AdminDisableRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Removes the existing GuardDuty delegated administrator of the organization. Only the organization's
        management account can run this API operation.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException InternalServerErrorException ``error`` is ``BadRequestException |
                InternalServerErrorException | RawError``."""
        return unwrap(
            await self._with_raw_response.disable_organization_admin_account(body=body, request_options=request_options)
        )

    async def enable_organization_admin_account(
        self,
        *,
        body: AdminEnableRequest | AdminEnableRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Designates an Amazon Web Services account within the organization as your GuardDuty delegated administrator.
        Only the organization's management account can run this API operation.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException InternalServerErrorException ``error`` is ``BadRequestException |
                InternalServerErrorException | RawError``."""
        return unwrap(
            await self._with_raw_response.enable_organization_admin_account(body=body, request_options=request_options)
        )

    async def list_organization_admin_accounts(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListOrganizationAdminAccountsResponse:
        """Lists the accounts designated as GuardDuty delegated administrators. Only the organization's management
        account can run this API operation.

        Args:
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
            await self._with_raw_response.list_organization_admin_accounts(
                max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    async def update_organization_configuration(
        self,
        detector_id: str,
        *,
        body: DetectorAdminRequest | DetectorAdminRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Configures the delegated administrator account with the provided values. You must provide a value for either
        autoEnableOrganizationMembers or autoEnable, but not both. Specifying both EKS Runtime Monitoring
        (EKS_RUNTIME_MONITORING) and Runtime Monitoring (RUNTIME_MONITORING) will cause an error. You can add only one
        of these two features because Runtime Monitoring already includes the threat detection for Amazon EKS resources.
        For more information, see Runtime Monitoring. There might be regional differences because some data sources
        might not be available in all the Amazon Web Services Regions where GuardDuty is presently supported. For more
        information, see Regions and endpoints.

        Args:
            detector_id: The ID of the detector that configures the delegated administrator. To find the detectorId in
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
            await self._with_raw_response.update_organization_configuration(
                detector_id, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncAdminWithRawResponse:
        return self._with_raw_response


class AdminWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def describe_organization_configuration(
        self,
        detector_id: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[DescribeOrganizationConfigurationResponse, DescribeOrganizationConfigurationErrorBody]:
        """Returns information about the account selected as the delegated administrator for GuardDuty. There might be
        regional differences because some data sources might not be available in all the Amazon Web Services Regions
        where GuardDuty is presently supported. For more information, see Regions and endpoints.

        Args:
            detector_id: The detector ID of the delegated administrator for which you need to retrieve the information.
                To find the detectorId in the current Region, see the Settings page in the GuardDuty console, or run the
                ListDetectors API.
            max_results: You can use this parameter to indicate the maximum number of items that you want in the
                response.
            next_token: You can use this parameter when paginating results. Set the value of this parameter to null on
                your first call to the list action. For subsequent calls to the action, fill nextToken in the request
                with the value of NextToken from the previous response to continue listing data.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/detector/{DetectorId}/admin"),
            path_params=[param[str]("DetectorId", detector_id)],
            query_params=[param[int | None]("maxResults", max_results), param[str | None]("nextToken", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DescribeOrganizationConfigurationResponse],
            error_mapper=describe_organization_configuration_error_mapper,
            request_options=request_options,
        )

    def disable_organization_admin_account(
        self,
        *,
        body: AdminDisableRequest | AdminDisableRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], DisableOrganizationAdminAccountErrorBody]:
        """Removes the existing GuardDuty delegated administrator of the organization. Only the organization's
        management account can run this API operation.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/admin/disable"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AdminDisableRequest | AdminDisableRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=disable_organization_admin_account_error_mapper,
            request_options=request_options,
        )

    def enable_organization_admin_account(
        self,
        *,
        body: AdminEnableRequest | AdminEnableRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], EnableOrganizationAdminAccountErrorBody]:
        """Designates an Amazon Web Services account within the organization as your GuardDuty delegated administrator.
        Only the organization's management account can run this API operation.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/admin/enable"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AdminEnableRequest | AdminEnableRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=enable_organization_admin_account_error_mapper,
            request_options=request_options,
        )

    def list_organization_admin_accounts(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListOrganizationAdminAccountsResponse, ListOrganizationAdminAccountsErrorBody]:
        """Lists the accounts designated as GuardDuty delegated administrators. Only the organization's management
        account can run this API operation.

        Args:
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
            url_template=self._server.default("/admin"),
            query_params=[param[int | None]("maxResults", max_results), param[str | None]("nextToken", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListOrganizationAdminAccountsResponse],
            error_mapper=list_organization_admin_accounts_error_mapper,
            request_options=request_options,
        )

    def update_organization_configuration(
        self,
        detector_id: str,
        *,
        body: DetectorAdminRequest | DetectorAdminRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UpdateOrganizationConfigurationErrorBody]:
        """Configures the delegated administrator account with the provided values. You must provide a value for either
        autoEnableOrganizationMembers or autoEnable, but not both. Specifying both EKS Runtime Monitoring
        (EKS_RUNTIME_MONITORING) and Runtime Monitoring (RUNTIME_MONITORING) will cause an error. You can add only one
        of these two features because Runtime Monitoring already includes the threat detection for Amazon EKS resources.
        For more information, see Runtime Monitoring. There might be regional differences because some data sources
        might not be available in all the Amazon Web Services Regions where GuardDuty is presently supported. For more
        information, see Regions and endpoints.

        Args:
            detector_id: The ID of the detector that configures the delegated administrator. To find the detectorId in
                the current Region, see the Settings page in the GuardDuty console, or run the ListDetectors API.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/detector/{DetectorId}/admin"),
            path_params=[param[str]("DetectorId", detector_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DetectorAdminRequest | DetectorAdminRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=update_organization_configuration_error_mapper,
            request_options=request_options,
        )


class AsyncAdminWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def describe_organization_configuration(
        self,
        detector_id: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[DescribeOrganizationConfigurationResponse, DescribeOrganizationConfigurationErrorBody]:
        """Returns information about the account selected as the delegated administrator for GuardDuty. There might be
        regional differences because some data sources might not be available in all the Amazon Web Services Regions
        where GuardDuty is presently supported. For more information, see Regions and endpoints.

        Args:
            detector_id: The detector ID of the delegated administrator for which you need to retrieve the information.
                To find the detectorId in the current Region, see the Settings page in the GuardDuty console, or run the
                ListDetectors API.
            max_results: You can use this parameter to indicate the maximum number of items that you want in the
                response.
            next_token: You can use this parameter when paginating results. Set the value of this parameter to null on
                your first call to the list action. For subsequent calls to the action, fill nextToken in the request
                with the value of NextToken from the previous response to continue listing data.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/detector/{DetectorId}/admin"),
            path_params=[param[str]("DetectorId", detector_id)],
            query_params=[param[int | None]("maxResults", max_results), param[str | None]("nextToken", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DescribeOrganizationConfigurationResponse],
            error_mapper=describe_organization_configuration_error_mapper,
            request_options=request_options,
        )

    async def disable_organization_admin_account(
        self,
        *,
        body: AdminDisableRequest | AdminDisableRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], DisableOrganizationAdminAccountErrorBody]:
        """Removes the existing GuardDuty delegated administrator of the organization. Only the organization's
        management account can run this API operation.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/admin/disable"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AdminDisableRequest | AdminDisableRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=disable_organization_admin_account_error_mapper,
            request_options=request_options,
        )

    async def enable_organization_admin_account(
        self,
        *,
        body: AdminEnableRequest | AdminEnableRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], EnableOrganizationAdminAccountErrorBody]:
        """Designates an Amazon Web Services account within the organization as your GuardDuty delegated administrator.
        Only the organization's management account can run this API operation.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/admin/enable"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AdminEnableRequest | AdminEnableRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=enable_organization_admin_account_error_mapper,
            request_options=request_options,
        )

    async def list_organization_admin_accounts(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListOrganizationAdminAccountsResponse, ListOrganizationAdminAccountsErrorBody]:
        """Lists the accounts designated as GuardDuty delegated administrators. Only the organization's management
        account can run this API operation.

        Args:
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
            url_template=self._server.default("/admin"),
            query_params=[param[int | None]("maxResults", max_results), param[str | None]("nextToken", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListOrganizationAdminAccountsResponse],
            error_mapper=list_organization_admin_accounts_error_mapper,
            request_options=request_options,
        )

    async def update_organization_configuration(
        self,
        detector_id: str,
        *,
        body: DetectorAdminRequest | DetectorAdminRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UpdateOrganizationConfigurationErrorBody]:
        """Configures the delegated administrator account with the provided values. You must provide a value for either
        autoEnableOrganizationMembers or autoEnable, but not both. Specifying both EKS Runtime Monitoring
        (EKS_RUNTIME_MONITORING) and Runtime Monitoring (RUNTIME_MONITORING) will cause an error. You can add only one
        of these two features because Runtime Monitoring already includes the threat detection for Amazon EKS resources.
        For more information, see Runtime Monitoring. There might be regional differences because some data sources
        might not be available in all the Amazon Web Services Regions where GuardDuty is presently supported. For more
        information, see Regions and endpoints.

        Args:
            detector_id: The ID of the detector that configures the delegated administrator. To find the detectorId in
                the current Region, see the Settings page in the GuardDuty console, or run the ListDetectors API.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/detector/{DetectorId}/admin"),
            path_params=[param[str]("DetectorId", detector_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DetectorAdminRequest | DetectorAdminRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=update_organization_configuration_error_mapper,
            request_options=request_options,
        )
