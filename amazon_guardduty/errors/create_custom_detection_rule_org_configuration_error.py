from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.access_denied_exception import AccessDeniedException
from ..models.bad_request_exception import BadRequestException
from ..models.conflict_exception import ConflictException
from ..models.internal_server_error_exception import InternalServerErrorException
from ..models.resource_not_found_exception import ResourceNotFoundException

CreateCustomDetectionRuleOrgConfigurationErrorBody: TypeAlias = (
    BadRequestException
    | AccessDeniedException
    | ResourceNotFoundException
    | ConflictException
    | InternalServerErrorException
    | RawError
)


@dataclass(frozen=True, slots=True)
class _CreateCustomDetectionRuleOrgConfigurationError:
    def map(self, status_code: int, content: bytes) -> CreateCustomDetectionRuleOrgConfigurationErrorBody:
        match status_code:
            case 400:
                return decode_json[BadRequestException](content)
            case 403:
                return decode_json[AccessDeniedException](content)
            case 404:
                return decode_json[ResourceNotFoundException](content)
            case 409:
                return decode_json[ConflictException](content)
            case 500:
                return decode_json[InternalServerErrorException](content)
            case _:
                return RawError(status_code, content)


create_custom_detection_rule_org_configuration_error_mapper: Final[
    ErrorMapper[CreateCustomDetectionRuleOrgConfigurationErrorBody]
] = _CreateCustomDetectionRuleOrgConfigurationError()
