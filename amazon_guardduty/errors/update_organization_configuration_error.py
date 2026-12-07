from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.bad_request_exception import BadRequestException
from ..models.internal_server_error_exception import InternalServerErrorException

UpdateOrganizationConfigurationErrorBody: TypeAlias = BadRequestException | InternalServerErrorException | RawError


@dataclass(frozen=True, slots=True)
class _UpdateOrganizationConfigurationError:
    def map(self, status_code: int, content: bytes) -> UpdateOrganizationConfigurationErrorBody:
        match status_code:
            case 400:
                return decode_json[BadRequestException](content)
            case 500:
                return decode_json[InternalServerErrorException](content)
            case _:
                return RawError(status_code, content)


update_organization_configuration_error_mapper: Final[
    ErrorMapper[UpdateOrganizationConfigurationErrorBody]
] = _UpdateOrganizationConfigurationError()
