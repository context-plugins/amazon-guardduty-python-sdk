from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.access_denied_exception import AccessDeniedException
from ..models.bad_request_exception import BadRequestException
from ..models.internal_server_error_exception import InternalServerErrorException
from ..models.resource_not_found_exception import ResourceNotFoundException

GetCustomDetectionRuleOrgConfigurationErrorBody: TypeAlias = (
    BadRequestException | AccessDeniedException | ResourceNotFoundException | InternalServerErrorException | RawError
)


@dataclass(frozen=True, slots=True)
class _GetCustomDetectionRuleOrgConfigurationError:
    def map(self, status_code: int, content: bytes) -> GetCustomDetectionRuleOrgConfigurationErrorBody:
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


get_custom_detection_rule_org_configuration_error_mapper: Final[
    ErrorMapper[GetCustomDetectionRuleOrgConfigurationErrorBody]
] = _GetCustomDetectionRuleOrgConfigurationError()
