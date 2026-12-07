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
from ..errors.delete_custom_detection_rule_association_error import (
    DeleteCustomDetectionRuleAssociationErrorBody,
    delete_custom_detection_rule_association_error_mapper,
)
from ..errors.get_custom_detection_rule_association_error import (
    GetCustomDetectionRuleAssociationErrorBody,
    get_custom_detection_rule_association_error_mapper,
)
from ..errors.update_custom_detection_rule_association_error import (
    UpdateCustomDetectionRuleAssociationErrorBody,
    update_custom_detection_rule_association_error_mapper,
)
from ..models.custom_detection_rule_rule_association_request import (
    CustomDetectionRuleRuleAssociationRequest,
    CustomDetectionRuleRuleAssociationRequestDict,
)
from ..models.get_custom_detection_rule_association_response import GetCustomDetectionRuleAssociationResponse
from ..server.server import Server


class Association:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = AssociationWithRawResponse(client, server, auth)

    def delete_custom_detection_rule_association(
        self, rule_id: str, association_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Disables a custom detection rule by deleting its association. This operation is idempotent.

        Args:
            rule_id: The unique identifier for the custom detection rule.
            association_id: The unique identifier for the association to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException BadRequestException InternalServerErrorException ResourceNotFoundException
                ``error`` is ``BadRequestException | AccessDeniedException | ResourceNotFoundException |
                InternalServerErrorException | RawError``."""
        return unwrap(
            self._with_raw_response.delete_custom_detection_rule_association(
                rule_id, association_id, request_options=request_options
            ),
        )

    def get_custom_detection_rule_association(
        self, rule_id: str, association_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetCustomDetectionRuleAssociationResponse:
        """Returns details for a custom detection rule association.

        Args:
            rule_id: The unique identifier for the custom detection rule.
            association_id: The unique identifier for the association.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException BadRequestException InternalServerErrorException ResourceNotFoundException
                ``error`` is ``BadRequestException | AccessDeniedException | ResourceNotFoundException |
                InternalServerErrorException | RawError``."""
        return unwrap(
            self._with_raw_response.get_custom_detection_rule_association(
                rule_id, association_id, request_options=request_options
            ),
        )

    def update_custom_detection_rule_association(
        self,
        rule_id: str,
        association_id: str,
        *,
        body: CustomDetectionRuleRuleAssociationRequest | CustomDetectionRuleRuleAssociationRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Updates the mode of an existing custom detection rule association.

        Args:
            rule_id: The unique identifier for the custom detection rule.
            association_id: The unique identifier for the association to update.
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
            self._with_raw_response.update_custom_detection_rule_association(
                rule_id, association_id, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AssociationWithRawResponse:
        return self._with_raw_response


class AsyncAssociation:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncAssociationWithRawResponse(client, server, auth)

    async def delete_custom_detection_rule_association(
        self, rule_id: str, association_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Disables a custom detection rule by deleting its association. This operation is idempotent.

        Args:
            rule_id: The unique identifier for the custom detection rule.
            association_id: The unique identifier for the association to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException BadRequestException InternalServerErrorException ResourceNotFoundException
                ``error`` is ``BadRequestException | AccessDeniedException | ResourceNotFoundException |
                InternalServerErrorException | RawError``."""
        return unwrap(
            await self._with_raw_response.delete_custom_detection_rule_association(
                rule_id, association_id, request_options=request_options
            ),
        )

    async def get_custom_detection_rule_association(
        self, rule_id: str, association_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetCustomDetectionRuleAssociationResponse:
        """Returns details for a custom detection rule association.

        Args:
            rule_id: The unique identifier for the custom detection rule.
            association_id: The unique identifier for the association.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException BadRequestException InternalServerErrorException ResourceNotFoundException
                ``error`` is ``BadRequestException | AccessDeniedException | ResourceNotFoundException |
                InternalServerErrorException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_custom_detection_rule_association(
                rule_id, association_id, request_options=request_options
            ),
        )

    async def update_custom_detection_rule_association(
        self,
        rule_id: str,
        association_id: str,
        *,
        body: CustomDetectionRuleRuleAssociationRequest | CustomDetectionRuleRuleAssociationRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Updates the mode of an existing custom detection rule association.

        Args:
            rule_id: The unique identifier for the custom detection rule.
            association_id: The unique identifier for the association to update.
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
            await self._with_raw_response.update_custom_detection_rule_association(
                rule_id, association_id, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncAssociationWithRawResponse:
        return self._with_raw_response


class AssociationWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def delete_custom_detection_rule_association(
        self, rule_id: str, association_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteCustomDetectionRuleAssociationErrorBody]:
        """Disables a custom detection rule by deleting its association. This operation is idempotent.

        Args:
            rule_id: The unique identifier for the custom detection rule.
            association_id: The unique identifier for the association to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/custom-detection-rule/rule/{RuleId}/association/{AssociationId}"),
            path_params=[param[str]("RuleId", rule_id), param[str]("AssociationId", association_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=delete_custom_detection_rule_association_error_mapper,
            request_options=request_options,
        )

    def get_custom_detection_rule_association(
        self, rule_id: str, association_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetCustomDetectionRuleAssociationResponse, GetCustomDetectionRuleAssociationErrorBody]:
        """Returns details for a custom detection rule association.

        Args:
            rule_id: The unique identifier for the custom detection rule.
            association_id: The unique identifier for the association.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/custom-detection-rule/rule/{RuleId}/association/{AssociationId}"),
            path_params=[param[str]("RuleId", rule_id), param[str]("AssociationId", association_id)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetCustomDetectionRuleAssociationResponse],
            error_mapper=get_custom_detection_rule_association_error_mapper,
            request_options=request_options,
        )

    def update_custom_detection_rule_association(
        self,
        rule_id: str,
        association_id: str,
        *,
        body: CustomDetectionRuleRuleAssociationRequest | CustomDetectionRuleRuleAssociationRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UpdateCustomDetectionRuleAssociationErrorBody]:
        """Updates the mode of an existing custom detection rule association.

        Args:
            rule_id: The unique identifier for the custom detection rule.
            association_id: The unique identifier for the association to update.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/custom-detection-rule/rule/{RuleId}/association/{AssociationId}"),
            path_params=[param[str]("RuleId", rule_id), param[str]("AssociationId", association_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                CustomDetectionRuleRuleAssociationRequest | CustomDetectionRuleRuleAssociationRequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=update_custom_detection_rule_association_error_mapper,
            request_options=request_options,
        )


class AsyncAssociationWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def delete_custom_detection_rule_association(
        self, rule_id: str, association_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteCustomDetectionRuleAssociationErrorBody]:
        """Disables a custom detection rule by deleting its association. This operation is idempotent.

        Args:
            rule_id: The unique identifier for the custom detection rule.
            association_id: The unique identifier for the association to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/custom-detection-rule/rule/{RuleId}/association/{AssociationId}"),
            path_params=[param[str]("RuleId", rule_id), param[str]("AssociationId", association_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=delete_custom_detection_rule_association_error_mapper,
            request_options=request_options,
        )

    async def get_custom_detection_rule_association(
        self, rule_id: str, association_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetCustomDetectionRuleAssociationResponse, GetCustomDetectionRuleAssociationErrorBody]:
        """Returns details for a custom detection rule association.

        Args:
            rule_id: The unique identifier for the custom detection rule.
            association_id: The unique identifier for the association.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/custom-detection-rule/rule/{RuleId}/association/{AssociationId}"),
            path_params=[param[str]("RuleId", rule_id), param[str]("AssociationId", association_id)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetCustomDetectionRuleAssociationResponse],
            error_mapper=get_custom_detection_rule_association_error_mapper,
            request_options=request_options,
        )

    async def update_custom_detection_rule_association(
        self,
        rule_id: str,
        association_id: str,
        *,
        body: CustomDetectionRuleRuleAssociationRequest | CustomDetectionRuleRuleAssociationRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UpdateCustomDetectionRuleAssociationErrorBody]:
        """Updates the mode of an existing custom detection rule association.

        Args:
            rule_id: The unique identifier for the custom detection rule.
            association_id: The unique identifier for the association to update.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/custom-detection-rule/rule/{RuleId}/association/{AssociationId}"),
            path_params=[param[str]("RuleId", rule_id), param[str]("AssociationId", association_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                CustomDetectionRuleRuleAssociationRequest | CustomDetectionRuleRuleAssociationRequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=update_custom_detection_rule_association_error_mapper,
            request_options=request_options,
        )
