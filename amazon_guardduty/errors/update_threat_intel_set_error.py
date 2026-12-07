from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.access_denied_exception import AccessDeniedException
from ..models.bad_request_exception import BadRequestException
from ..models.internal_server_error_exception import InternalServerErrorException

UpdateThreatIntelSetErrorBody: TypeAlias = (
    BadRequestException | AccessDeniedException | InternalServerErrorException | RawError
)


@dataclass(frozen=True, slots=True)
class _UpdateThreatIntelSetError:
    def map(self, status_code: int, content: bytes) -> UpdateThreatIntelSetErrorBody:
        match status_code:
            case 400:
                return decode_json[BadRequestException](content)
            case 403:
                return decode_json[AccessDeniedException](content)
            case 500:
                return decode_json[InternalServerErrorException](content)
            case _:
                return RawError(status_code, content)


update_threat_intel_set_error_mapper: Final[ErrorMapper[UpdateThreatIntelSetErrorBody]] = _UpdateThreatIntelSetError()
