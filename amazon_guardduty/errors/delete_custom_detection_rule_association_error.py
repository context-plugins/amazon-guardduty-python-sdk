from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.access_denied_exception import AccessDeniedException
from ..models.bad_request_exception import BadRequestException
from ..models.internal_server_error_exception import InternalServerErrorException
from ..models.resource_not_found_exception import ResourceNotFoundException

DeleteCustomDetectionRuleAssociationErrorBody: TypeAlias = (
    BadRequestException | AccessDeniedException | ResourceNotFoundException | InternalServerErrorException | RawError
)


@dataclass(frozen=True, slots=True)
class _DeleteCustomDetectionRuleAssociationError:
    def map(self, status_code: int, content: bytes) -> DeleteCustomDetectionRuleAssociationErrorBody:
        match status_code:
            case 400:
                return decode_json[BadRequestException](content)
            case 403:
                return decode_json[AccessDeniedException](content)
            case 404:
                return decode_json[ResourceNotFoundException](content)
            case 500:
                return decode_json[InternalServerErrorException](content)
            case _:
                return RawError(status_code, content)


delete_custom_detection_rule_association_error_mapper: Final[
    ErrorMapper[DeleteCustomDetectionRuleAssociationErrorBody]
] = _DeleteCustomDetectionRuleAssociationError()
