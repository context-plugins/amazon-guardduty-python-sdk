from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.bad_request_exception import BadRequestException
from ..models.internal_server_error_exception import InternalServerErrorException

DeleteThreatIntelSet2ErrorBody: TypeAlias = BadRequestException | InternalServerErrorException | RawError


@dataclass(frozen=True, slots=True)
class _DeleteThreatIntelSet2Error:
    def map(self, status_code: int, content: bytes) -> DeleteThreatIntelSet2ErrorBody:
        match status_code:
            case 400:
                return decode_json[BadRequestException](content)
            case 500:
                return decode_json[InternalServerErrorException](content)
            case _:
                return RawError(status_code, content)


delete_threat_intel_set2_error_mapper: Final[
    ErrorMapper[DeleteThreatIntelSet2ErrorBody]
] = _DeleteThreatIntelSet2Error()
