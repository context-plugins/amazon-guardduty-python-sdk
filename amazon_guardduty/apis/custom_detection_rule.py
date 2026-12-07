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
from ..errors.create_custom_detection_rule_association_error import (
    CreateCustomDetectionRuleAssociationErrorBody,
    create_custom_detection_rule_association_error_mapper,
)
from ..errors.create_custom_detection_rule_org_configuration_error import (
    CreateCustomDetectionRuleOrgConfigurationErrorBody,
    create_custom_detection_rule_org_configuration_error_mapper,
)
from ..errors.delete_custom_detection_rule_org_configuration_error import (
    DeleteCustomDetectionRuleOrgConfigurationErrorBody,
    delete_custom_detection_rule_org_configuration_error_mapper,
)
from ..errors.get_custom_detection_rule_error import (
    GetCustomDetectionRuleErrorBody,
    get_custom_detection_rule_error_mapper,
)
from ..errors.get_custom_detection_rule_org_configuration_error import (
    GetCustomDetectionRuleOrgConfigurationErrorBody,
    get_custom_detection_rule_org_configuration_error_mapper,
)
from ..errors.list_custom_detection_rule_associations_error import (
    ListCustomDetectionRuleAssociationsErrorBody,
    list_custom_detection_rule_associations_error_mapper,
)
from ..errors.list_custom_detection_rule_org_configurations_error import (
    ListCustomDetectionRuleOrgConfigurationsErrorBody,
    list_custom_detection_rule_org_configurations_error_mapper,
)
from ..errors.list_custom_detection_rules_error import (
    ListCustomDetectionRulesErrorBody,
    list_custom_detection_rules_error_mapper,
)
from ..errors.update_custom_detection_rule_org_configuration_error import (
    UpdateCustomDetectionRuleOrgConfigurationErrorBody,
    update_custom_detection_rule_org_configuration_error_mapper,
)
from ..models.create_custom_detection_rule_association_response import CreateCustomDetectionRuleAssociationResponse
from ..models.custom_detection_rule_association_request import (
    CustomDetectionRuleAssociationRequest,
    CustomDetectionRuleAssociationRequestDict,
)
from ..models.custom_detection_rule_org_configuration_request import (
    CustomDetectionRuleOrgConfigurationRequest,
    CustomDetectionRuleOrgConfigurationRequestDict,
)
from ..models.custom_detection_rule_org_configuration_request_update_custom_detection_rule_org_configuration import (
    CustomDetectionRuleOrgConfigurationRequestUpdateCustomDetectionRuleOrgConfiguration,
    CustomDetectionRuleOrgConfigurationRequestUpdateCustomDetectionRuleOrgConfigurationDict,
)
from ..models.custom_detection_rule_rule_request import (
    CustomDetectionRuleRuleRequest,
    CustomDetectionRuleRuleRequestDict,
)
from ..models.enums.mode_variant_aqzxpl import ModeVariantAqzxplOrStr
from ..models.enums.status_list_custom_detection_rule_org_configurations import (
    StatusListCustomDetectionRuleOrgConfigurationsOrStr,
)
from ..models.get_custom_detection_rule_org_configuration_response import GetCustomDetectionRuleOrgConfigurationResponse
from ..models.get_custom_detection_rule_response import GetCustomDetectionRuleResponse
from ..models.list_custom_detection_rule_associations_response import ListCustomDetectionRuleAssociationsResponse
from ..models.list_custom_detection_rule_org_configurations_response import (
    ListCustomDetectionRuleOrgConfigurationsResponse,
)
from ..models.list_custom_detection_rules_response import ListCustomDetectionRulesResponse
from ..server.server import Server


class CustomDetectionRule:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = CustomDetectionRuleWithRawResponse(client, server, auth)

    def create_custom_detection_rule_association(
        self,
        *,
        body: CustomDetectionRuleAssociationRequest | CustomDetectionRuleAssociationRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateCustomDetectionRuleAssociationResponse:
        """Enables a custom detection rule for your account by creating an association. You specify the rule and the
        mode in which it operates.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException BadRequestException ConflictException InternalServerErrorException
                ResourceNotFoundException ``error`` is ``BadRequestException | AccessDeniedException |
                ResourceNotFoundException | ConflictException | InternalServerErrorException | RawError``."""
        return unwrap(
            self._with_raw_response.create_custom_detection_rule_association(body=body, request_options=request_options)
        )

    def create_custom_detection_rule_org_configuration(
        self,
        *,
        body: CustomDetectionRuleOrgConfigurationRequest | CustomDetectionRuleOrgConfigurationRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Creates an organization-level configuration that enables a custom detection rule across your organization.
        This operation is available only to the delegated administrator account.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException BadRequestException ConflictException InternalServerErrorException
                ResourceNotFoundException ``error`` is ``BadRequestException | AccessDeniedException |
                ResourceNotFoundException | ConflictException | InternalServerErrorException | RawError``."""
        return unwrap(
            self._with_raw_response.create_custom_detection_rule_org_configuration(
                body=body, request_options=request_options
            ),
        )

    def delete_custom_detection_rule_org_configuration(
        self, rule_id: str, mode: ModeVariantAqzxplOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Deletes the organization-level configuration for a custom detection rule. This operation is available only to
        the delegated administrator account.

        Args:
            rule_id: The unique identifier for the custom detection rule.
            mode: The execution mode of the organization configuration to delete. Valid values: LIVE | DRY_RUN.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException BadRequestException ConflictException InternalServerErrorException
                ResourceNotFoundException ``error`` is ``BadRequestException | AccessDeniedException |
                ResourceNotFoundException | ConflictException | InternalServerErrorException | RawError``."""
        return unwrap(
            self._with_raw_response.delete_custom_detection_rule_org_configuration(
                rule_id, mode, request_options=request_options
            ),
        )

    def get_custom_detection_rule(
        self, rule_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetCustomDetectionRuleResponse:
        """Returns details for a custom detection rule in GuardDuty, including its detection logic.

        Args:
            rule_id: The unique identifier for the custom detection rule.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException BadRequestException InternalServerErrorException ResourceNotFoundException
                ``error`` is ``BadRequestException | AccessDeniedException | ResourceNotFoundException |
                InternalServerErrorException | RawError``."""
        return unwrap(self._with_raw_response.get_custom_detection_rule(rule_id, request_options=request_options))

    def get_custom_detection_rule_org_configuration(
        self, rule_id: str, mode: ModeVariantAqzxplOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetCustomDetectionRuleOrgConfigurationResponse:
        """Returns the organization-level configuration for a custom detection rule.

        Args:
            rule_id: The unique identifier for the custom detection rule.
            mode: The execution mode of the organization configuration to retrieve. Valid values: LIVE | DRY_RUN.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException BadRequestException InternalServerErrorException ResourceNotFoundException
                ``error`` is ``BadRequestException | AccessDeniedException | ResourceNotFoundException |
                InternalServerErrorException | RawError``."""
        return unwrap(
            self._with_raw_response.get_custom_detection_rule_org_configuration(
                rule_id, mode, request_options=request_options
            ),
        )

    def list_custom_detection_rule_associations(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        rule_id: str | None = None,
        mode: ModeVariantAqzxplOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListCustomDetectionRuleAssociationsResponse:
        """Returns all custom detection rule associations for your account. You can filter by rule ID and mode.

        Args:
            max_results: The maximum number of results to return in a single page. Minimum value of 1, maximum value of
                100.
            next_token: A pagination token from a previous response. Use this token to retrieve the next page of
                results.
            rule_id: The unique identifier for the custom detection rule to filter associations by.
            mode: The rule execution mode to filter associations by.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException BadRequestException InternalServerErrorException ``error`` is
                ``BadRequestException | AccessDeniedException | InternalServerErrorException | RawError``."""
        return unwrap(
            self._with_raw_response.list_custom_detection_rule_associations(
                max_results=max_results,
                next_token=next_token,
                rule_id=rule_id,
                mode=mode,
                request_options=request_options,
            ),
        )

    def list_custom_detection_rule_org_configurations(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        status: StatusListCustomDetectionRuleOrgConfigurationsOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListCustomDetectionRuleOrgConfigurationsResponse:
        """Returns all organization-level configurations for custom detection rules. You can filter the results by
        status.

        Args:
            max_results: The maximum number of results to return in a single page. Minimum value of 1, maximum value of
                100.
            next_token: A pagination token from a previous response. Use this token to retrieve the next page of
                results.
            status: The configuration status to filter by.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException BadRequestException InternalServerErrorException ``error`` is
                ``BadRequestException | AccessDeniedException | InternalServerErrorException | RawError``."""
        return unwrap(
            self._with_raw_response.list_custom_detection_rule_org_configurations(
                max_results=max_results, next_token=next_token, status=status, request_options=request_options
            ),
        )

    def list_custom_detection_rules(
        self,
        *,
        body: CustomDetectionRuleRuleRequest | CustomDetectionRuleRuleRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListCustomDetectionRulesResponse:
        """Returns all available custom detection rules in GuardDuty. You can filter the results by data source,
        severity, tactic, technique, and service.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException BadRequestException InternalServerErrorException ``error`` is
                ``BadRequestException | AccessDeniedException | InternalServerErrorException | RawError``."""
        return unwrap(self._with_raw_response.list_custom_detection_rules(body=body, request_options=request_options))

    def update_custom_detection_rule_org_configuration(
        self,
        rule_id: str,
        *,
        body: (
            CustomDetectionRuleOrgConfigurationRequestUpdateCustomDetectionRuleOrgConfiguration
            | CustomDetectionRuleOrgConfigurationRequestUpdateCustomDetectionRuleOrgConfigurationDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Updates the organization-level configuration for a custom detection rule, including the mode and
        include/exclude account lists.

        Args:
            rule_id: The unique identifier for the custom detection rule.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException BadRequestException ConflictException InternalServerErrorException
                ResourceNotFoundException ``error`` is ``BadRequestException | AccessDeniedException |
                ResourceNotFoundException | ConflictException | InternalServerErrorException | RawError``."""
        return unwrap(
            self._with_raw_response.update_custom_detection_rule_org_configuration(
                rule_id, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> CustomDetectionRuleWithRawResponse:
        return self._with_raw_response


class AsyncCustomDetectionRule:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncCustomDetectionRuleWithRawResponse(client, server, auth)

    async def create_custom_detection_rule_association(
        self,
        *,
        body: CustomDetectionRuleAssociationRequest | CustomDetectionRuleAssociationRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateCustomDetectionRuleAssociationResponse:
        """Enables a custom detection rule for your account by creating an association. You specify the rule and the
        mode in which it operates.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException BadRequestException ConflictException InternalServerErrorException
                ResourceNotFoundException ``error`` is ``BadRequestException | AccessDeniedException |
                ResourceNotFoundException | ConflictException | InternalServerErrorException | RawError``."""
        return unwrap(
            await self._with_raw_response.create_custom_detection_rule_association(
                body=body, request_options=request_options
            ),
        )

    async def create_custom_detection_rule_org_configuration(
        self,
        *,
        body: CustomDetectionRuleOrgConfigurationRequest | CustomDetectionRuleOrgConfigurationRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Creates an organization-level configuration that enables a custom detection rule across your organization.
        This operation is available only to the delegated administrator account.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException BadRequestException ConflictException InternalServerErrorException
                ResourceNotFoundException ``error`` is ``BadRequestException | AccessDeniedException |
                ResourceNotFoundException | ConflictException | InternalServerErrorException | RawError``."""
        return unwrap(
            await self._with_raw_response.create_custom_detection_rule_org_configuration(
                body=body, request_options=request_options
            ),
        )

    async def delete_custom_detection_rule_org_configuration(
        self, rule_id: str, mode: ModeVariantAqzxplOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Deletes the organization-level configuration for a custom detection rule. This operation is available only to
        the delegated administrator account.

        Args:
            rule_id: The unique identifier for the custom detection rule.
            mode: The execution mode of the organization configuration to delete. Valid values: LIVE | DRY_RUN.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException BadRequestException ConflictException InternalServerErrorException
                ResourceNotFoundException ``error`` is ``BadRequestException | AccessDeniedException |
                ResourceNotFoundException | ConflictException | InternalServerErrorException | RawError``."""
        return unwrap(
            await self._with_raw_response.delete_custom_detection_rule_org_configuration(
                rule_id, mode, request_options=request_options
            ),
        )

    async def get_custom_detection_rule(
        self, rule_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetCustomDetectionRuleResponse:
        """Returns details for a custom detection rule in GuardDuty, including its detection logic.

        Args:
            rule_id: The unique identifier for the custom detection rule.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException BadRequestException InternalServerErrorException ResourceNotFoundException
                ``error`` is ``BadRequestException | AccessDeniedException | ResourceNotFoundException |
                InternalServerErrorException | RawError``."""
        return unwrap(await self._with_raw_response.get_custom_detection_rule(rule_id, request_options=request_options))

    async def get_custom_detection_rule_org_configuration(
        self, rule_id: str, mode: ModeVariantAqzxplOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetCustomDetectionRuleOrgConfigurationResponse:
        """Returns the organization-level configuration for a custom detection rule.

        Args:
            rule_id: The unique identifier for the custom detection rule.
            mode: The execution mode of the organization configuration to retrieve. Valid values: LIVE | DRY_RUN.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException BadRequestException InternalServerErrorException ResourceNotFoundException
                ``error`` is ``BadRequestException | AccessDeniedException | ResourceNotFoundException |
                InternalServerErrorException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_custom_detection_rule_org_configuration(
                rule_id, mode, request_options=request_options
            ),
        )

    async def list_custom_detection_rule_associations(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        rule_id: str | None = None,
        mode: ModeVariantAqzxplOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListCustomDetectionRuleAssociationsResponse:
        """Returns all custom detection rule associations for your account. You can filter by rule ID and mode.

        Args:
            max_results: The maximum number of results to return in a single page. Minimum value of 1, maximum value of
                100.
            next_token: A pagination token from a previous response. Use this token to retrieve the next page of
                results.
            rule_id: The unique identifier for the custom detection rule to filter associations by.
            mode: The rule execution mode to filter associations by.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException BadRequestException InternalServerErrorException ``error`` is
                ``BadRequestException | AccessDeniedException | InternalServerErrorException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_custom_detection_rule_associations(
                max_results=max_results,
                next_token=next_token,
                rule_id=rule_id,
                mode=mode,
                request_options=request_options,
            ),
        )

    async def list_custom_detection_rule_org_configurations(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        status: StatusListCustomDetectionRuleOrgConfigurationsOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListCustomDetectionRuleOrgConfigurationsResponse:
        """Returns all organization-level configurations for custom detection rules. You can filter the results by
        status.

        Args:
            max_results: The maximum number of results to return in a single page. Minimum value of 1, maximum value of
                100.
            next_token: A pagination token from a previous response. Use this token to retrieve the next page of
                results.
            status: The configuration status to filter by.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException BadRequestException InternalServerErrorException ``error`` is
                ``BadRequestException | AccessDeniedException | InternalServerErrorException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_custom_detection_rule_org_configurations(
                max_results=max_results, next_token=next_token, status=status, request_options=request_options
            ),
        )

    async def list_custom_detection_rules(
        self,
        *,
        body: CustomDetectionRuleRuleRequest | CustomDetectionRuleRuleRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListCustomDetectionRulesResponse:
        """Returns all available custom detection rules in GuardDuty. You can filter the results by data source,
        severity, tactic, technique, and service.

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
            await self._with_raw_response.list_custom_detection_rules(body=body, request_options=request_options)
        )

    async def update_custom_detection_rule_org_configuration(
        self,
        rule_id: str,
        *,
        body: (
            CustomDetectionRuleOrgConfigurationRequestUpdateCustomDetectionRuleOrgConfiguration
            | CustomDetectionRuleOrgConfigurationRequestUpdateCustomDetectionRuleOrgConfigurationDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Updates the organization-level configuration for a custom detection rule, including the mode and
        include/exclude account lists.

        Args:
            rule_id: The unique identifier for the custom detection rule.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException BadRequestException ConflictException InternalServerErrorException
                ResourceNotFoundException ``error`` is ``BadRequestException | AccessDeniedException |
                ResourceNotFoundException | ConflictException | InternalServerErrorException | RawError``."""
        return unwrap(
            await self._with_raw_response.update_custom_detection_rule_org_configuration(
                rule_id, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncCustomDetectionRuleWithRawResponse:
        return self._with_raw_response


class CustomDetectionRuleWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_custom_detection_rule_association(
        self,
        *,
        body: CustomDetectionRuleAssociationRequest | CustomDetectionRuleAssociationRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateCustomDetectionRuleAssociationResponse, CreateCustomDetectionRuleAssociationErrorBody]:
        """Enables a custom detection rule for your account by creating an association. You specify the rule and the
        mode in which it operates.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/custom-detection-rule/association"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[CustomDetectionRuleAssociationRequest | CustomDetectionRuleAssociationRequestDict | None](
                body
            ),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateCustomDetectionRuleAssociationResponse],
            error_mapper=create_custom_detection_rule_association_error_mapper,
            request_options=request_options,
        )

    def create_custom_detection_rule_org_configuration(
        self,
        *,
        body: CustomDetectionRuleOrgConfigurationRequest | CustomDetectionRuleOrgConfigurationRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], CreateCustomDetectionRuleOrgConfigurationErrorBody]:
        """Creates an organization-level configuration that enables a custom detection rule across your organization.
        This operation is available only to the delegated administrator account.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/custom-detection-rule/org-configuration"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                CustomDetectionRuleOrgConfigurationRequest | CustomDetectionRuleOrgConfigurationRequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=create_custom_detection_rule_org_configuration_error_mapper,
            request_options=request_options,
        )

    def delete_custom_detection_rule_org_configuration(
        self, rule_id: str, mode: ModeVariantAqzxplOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteCustomDetectionRuleOrgConfigurationErrorBody]:
        """Deletes the organization-level configuration for a custom detection rule. This operation is available only to
        the delegated administrator account.

        Args:
            rule_id: The unique identifier for the custom detection rule.
            mode: The execution mode of the organization configuration to delete. Valid values: LIVE | DRY_RUN.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/custom-detection-rule/org-configuration/{RuleId}"),
            path_params=[param[str]("RuleId", rule_id)],
            query_params=[param[ModeVariantAqzxplOrStr]("mode", mode)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=delete_custom_detection_rule_org_configuration_error_mapper,
            request_options=request_options,
        )

    def get_custom_detection_rule(
        self, rule_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetCustomDetectionRuleResponse, GetCustomDetectionRuleErrorBody]:
        """Returns details for a custom detection rule in GuardDuty, including its detection logic.

        Args:
            rule_id: The unique identifier for the custom detection rule.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/custom-detection-rule/rule/{RuleId}"),
            path_params=[param[str]("RuleId", rule_id)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetCustomDetectionRuleResponse],
            error_mapper=get_custom_detection_rule_error_mapper,
            request_options=request_options,
        )

    def get_custom_detection_rule_org_configuration(
        self, rule_id: str, mode: ModeVariantAqzxplOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetCustomDetectionRuleOrgConfigurationResponse, GetCustomDetectionRuleOrgConfigurationErrorBody]:
        """Returns the organization-level configuration for a custom detection rule.

        Args:
            rule_id: The unique identifier for the custom detection rule.
            mode: The execution mode of the organization configuration to retrieve. Valid values: LIVE | DRY_RUN.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/custom-detection-rule/org-configuration/{RuleId}"),
            path_params=[param[str]("RuleId", rule_id)],
            query_params=[param[ModeVariantAqzxplOrStr]("mode", mode)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetCustomDetectionRuleOrgConfigurationResponse],
            error_mapper=get_custom_detection_rule_org_configuration_error_mapper,
            request_options=request_options,
        )

    def list_custom_detection_rule_associations(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        rule_id: str | None = None,
        mode: ModeVariantAqzxplOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListCustomDetectionRuleAssociationsResponse, ListCustomDetectionRuleAssociationsErrorBody]:
        """Returns all custom detection rule associations for your account. You can filter by rule ID and mode.

        Args:
            max_results: The maximum number of results to return in a single page. Minimum value of 1, maximum value of
                100.
            next_token: A pagination token from a previous response. Use this token to retrieve the next page of
                results.
            rule_id: The unique identifier for the custom detection rule to filter associations by.
            mode: The rule execution mode to filter associations by.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/custom-detection-rule/association"),
            query_params=[
                param[int | None]("maxResults", max_results),
                param[str | None]("nextToken", next_token),
                param[str | None]("ruleId", rule_id),
                param[ModeVariantAqzxplOrStr | None]("mode", mode),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListCustomDetectionRuleAssociationsResponse],
            error_mapper=list_custom_detection_rule_associations_error_mapper,
            request_options=request_options,
        )

    def list_custom_detection_rule_org_configurations(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        status: StatusListCustomDetectionRuleOrgConfigurationsOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListCustomDetectionRuleOrgConfigurationsResponse, ListCustomDetectionRuleOrgConfigurationsErrorBody]:
        """Returns all organization-level configurations for custom detection rules. You can filter the results by
        status.

        Args:
            max_results: The maximum number of results to return in a single page. Minimum value of 1, maximum value of
                100.
            next_token: A pagination token from a previous response. Use this token to retrieve the next page of
                results.
            status: The configuration status to filter by.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/custom-detection-rule/org-configuration"),
            query_params=[
                param[int | None]("maxResults", max_results),
                param[str | None]("nextToken", next_token),
                param[StatusListCustomDetectionRuleOrgConfigurationsOrStr | None]("status", status),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListCustomDetectionRuleOrgConfigurationsResponse],
            error_mapper=list_custom_detection_rule_org_configurations_error_mapper,
            request_options=request_options,
        )

    def list_custom_detection_rules(
        self,
        *,
        body: CustomDetectionRuleRuleRequest | CustomDetectionRuleRuleRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListCustomDetectionRulesResponse, ListCustomDetectionRulesErrorBody]:
        """Returns all available custom detection rules in GuardDuty. You can filter the results by data source,
        severity, tactic, technique, and service.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/custom-detection-rule/rule"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[CustomDetectionRuleRuleRequest | CustomDetectionRuleRuleRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListCustomDetectionRulesResponse],
            error_mapper=list_custom_detection_rules_error_mapper,
            request_options=request_options,
        )

    def update_custom_detection_rule_org_configuration(
        self,
        rule_id: str,
        *,
        body: (
            CustomDetectionRuleOrgConfigurationRequestUpdateCustomDetectionRuleOrgConfiguration
            | CustomDetectionRuleOrgConfigurationRequestUpdateCustomDetectionRuleOrgConfigurationDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UpdateCustomDetectionRuleOrgConfigurationErrorBody]:
        """Updates the organization-level configuration for a custom detection rule, including the mode and
        include/exclude account lists.

        Args:
            rule_id: The unique identifier for the custom detection rule.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/custom-detection-rule/org-configuration/{RuleId}"),
            path_params=[param[str]("RuleId", rule_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    CustomDetectionRuleOrgConfigurationRequestUpdateCustomDetectionRuleOrgConfiguration
                    | CustomDetectionRuleOrgConfigurationRequestUpdateCustomDetectionRuleOrgConfigurationDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=update_custom_detection_rule_org_configuration_error_mapper,
            request_options=request_options,
        )


class AsyncCustomDetectionRuleWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_custom_detection_rule_association(
        self,
        *,
        body: CustomDetectionRuleAssociationRequest | CustomDetectionRuleAssociationRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateCustomDetectionRuleAssociationResponse, CreateCustomDetectionRuleAssociationErrorBody]:
        """Enables a custom detection rule for your account by creating an association. You specify the rule and the
        mode in which it operates.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/custom-detection-rule/association"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[CustomDetectionRuleAssociationRequest | CustomDetectionRuleAssociationRequestDict | None](
                body
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateCustomDetectionRuleAssociationResponse],
            error_mapper=create_custom_detection_rule_association_error_mapper,
            request_options=request_options,
        )

    async def create_custom_detection_rule_org_configuration(
        self,
        *,
        body: CustomDetectionRuleOrgConfigurationRequest | CustomDetectionRuleOrgConfigurationRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], CreateCustomDetectionRuleOrgConfigurationErrorBody]:
        """Creates an organization-level configuration that enables a custom detection rule across your organization.
        This operation is available only to the delegated administrator account.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/custom-detection-rule/org-configuration"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                CustomDetectionRuleOrgConfigurationRequest | CustomDetectionRuleOrgConfigurationRequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=create_custom_detection_rule_org_configuration_error_mapper,
            request_options=request_options,
        )

    async def delete_custom_detection_rule_org_configuration(
        self, rule_id: str, mode: ModeVariantAqzxplOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteCustomDetectionRuleOrgConfigurationErrorBody]:
        """Deletes the organization-level configuration for a custom detection rule. This operation is available only to
        the delegated administrator account.

        Args:
            rule_id: The unique identifier for the custom detection rule.
            mode: The execution mode of the organization configuration to delete. Valid values: LIVE | DRY_RUN.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/custom-detection-rule/org-configuration/{RuleId}"),
            path_params=[param[str]("RuleId", rule_id)],
            query_params=[param[ModeVariantAqzxplOrStr]("mode", mode)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=delete_custom_detection_rule_org_configuration_error_mapper,
            request_options=request_options,
        )

    async def get_custom_detection_rule(
        self, rule_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetCustomDetectionRuleResponse, GetCustomDetectionRuleErrorBody]:
        """Returns details for a custom detection rule in GuardDuty, including its detection logic.

        Args:
            rule_id: The unique identifier for the custom detection rule.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/custom-detection-rule/rule/{RuleId}"),
            path_params=[param[str]("RuleId", rule_id)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetCustomDetectionRuleResponse],
            error_mapper=get_custom_detection_rule_error_mapper,
            request_options=request_options,
        )

    async def get_custom_detection_rule_org_configuration(
        self, rule_id: str, mode: ModeVariantAqzxplOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetCustomDetectionRuleOrgConfigurationResponse, GetCustomDetectionRuleOrgConfigurationErrorBody]:
        """Returns the organization-level configuration for a custom detection rule.

        Args:
            rule_id: The unique identifier for the custom detection rule.
            mode: The execution mode of the organization configuration to retrieve. Valid values: LIVE | DRY_RUN.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/custom-detection-rule/org-configuration/{RuleId}"),
            path_params=[param[str]("RuleId", rule_id)],
            query_params=[param[ModeVariantAqzxplOrStr]("mode", mode)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetCustomDetectionRuleOrgConfigurationResponse],
            error_mapper=get_custom_detection_rule_org_configuration_error_mapper,
            request_options=request_options,
        )

    async def list_custom_detection_rule_associations(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        rule_id: str | None = None,
        mode: ModeVariantAqzxplOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListCustomDetectionRuleAssociationsResponse, ListCustomDetectionRuleAssociationsErrorBody]:
        """Returns all custom detection rule associations for your account. You can filter by rule ID and mode.

        Args:
            max_results: The maximum number of results to return in a single page. Minimum value of 1, maximum value of
                100.
            next_token: A pagination token from a previous response. Use this token to retrieve the next page of
                results.
            rule_id: The unique identifier for the custom detection rule to filter associations by.
            mode: The rule execution mode to filter associations by.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/custom-detection-rule/association"),
            query_params=[
                param[int | None]("maxResults", max_results),
                param[str | None]("nextToken", next_token),
                param[str | None]("ruleId", rule_id),
                param[ModeVariantAqzxplOrStr | None]("mode", mode),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListCustomDetectionRuleAssociationsResponse],
            error_mapper=list_custom_detection_rule_associations_error_mapper,
            request_options=request_options,
        )

    async def list_custom_detection_rule_org_configurations(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        status: StatusListCustomDetectionRuleOrgConfigurationsOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListCustomDetectionRuleOrgConfigurationsResponse, ListCustomDetectionRuleOrgConfigurationsErrorBody]:
        """Returns all organization-level configurations for custom detection rules. You can filter the results by
        status.

        Args:
            max_results: The maximum number of results to return in a single page. Minimum value of 1, maximum value of
                100.
            next_token: A pagination token from a previous response. Use this token to retrieve the next page of
                results.
            status: The configuration status to filter by.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/custom-detection-rule/org-configuration"),
            query_params=[
                param[int | None]("maxResults", max_results),
                param[str | None]("nextToken", next_token),
                param[StatusListCustomDetectionRuleOrgConfigurationsOrStr | None]("status", status),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListCustomDetectionRuleOrgConfigurationsResponse],
            error_mapper=list_custom_detection_rule_org_configurations_error_mapper,
            request_options=request_options,
        )

    async def list_custom_detection_rules(
        self,
        *,
        body: CustomDetectionRuleRuleRequest | CustomDetectionRuleRuleRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListCustomDetectionRulesResponse, ListCustomDetectionRulesErrorBody]:
        """Returns all available custom detection rules in GuardDuty. You can filter the results by data source,
        severity, tactic, technique, and service.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/custom-detection-rule/rule"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[CustomDetectionRuleRuleRequest | CustomDetectionRuleRuleRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListCustomDetectionRulesResponse],
            error_mapper=list_custom_detection_rules_error_mapper,
            request_options=request_options,
        )

    async def update_custom_detection_rule_org_configuration(
        self,
        rule_id: str,
        *,
        body: (
            CustomDetectionRuleOrgConfigurationRequestUpdateCustomDetectionRuleOrgConfiguration
            | CustomDetectionRuleOrgConfigurationRequestUpdateCustomDetectionRuleOrgConfigurationDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UpdateCustomDetectionRuleOrgConfigurationErrorBody]:
        """Updates the organization-level configuration for a custom detection rule, including the mode and
        include/exclude account lists.

        Args:
            rule_id: The unique identifier for the custom detection rule.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/custom-detection-rule/org-configuration/{RuleId}"),
            path_params=[param[str]("RuleId", rule_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    CustomDetectionRuleOrgConfigurationRequestUpdateCustomDetectionRuleOrgConfiguration
                    | CustomDetectionRuleOrgConfigurationRequestUpdateCustomDetectionRuleOrgConfigurationDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=update_custom_detection_rule_org_configuration_error_mapper,
            request_options=request_options,
        )
