from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.access_denied_exception import AccessDeniedException
from ..models.bad_request_exception import BadRequestException
from ..models.internal_server_error_exception import InternalServerErrorException

ListCustomDetectionRuleOrgConfigurationsErrorBody: TypeAlias = (
    BadRequestException | AccessDeniedException | InternalServerErrorException | RawError
)


@dataclass(frozen=True, slots=True)
class _ListCustomDetectionRuleOrgConfigurationsError:
    def map(self, status_code: int, content: bytes) -> ListCustomDetectionRuleOrgConfigurationsErrorBody:
        match status_code:
            case 400:
                return decode_json[BadRequestException](content)
            case 403:
                return decode_json[AccessDeniedException](content)
            case 500:
                return decode_json[InternalServerErrorException](content)
            case _:
                return RawError(status_code, content)


list_custom_detection_rule_org_configurations_error_mapper: Final[
    ErrorMapper[ListCustomDetectionRuleOrgConfigurationsErrorBody]
] = _ListCustomDetectionRuleOrgConfigurationsError()
