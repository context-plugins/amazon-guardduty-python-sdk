from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.bad_request_exception import BadRequestException
from ..models.internal_server_error_exception import InternalServerErrorException

CreatePublishingDestination2ErrorBody: TypeAlias = BadRequestException | InternalServerErrorException | RawError


@dataclass(frozen=True, slots=True)
class _CreatePublishingDestination2Error:
    def map(self, status_code: int, content: bytes) -> CreatePublishingDestination2ErrorBody:
        match status_code:
            case 400:
                return decode_json[BadRequestException](content)
            case 500:
                return decode_json[InternalServerErrorException](content)
            case _:
                return RawError(status_code, content)


create_publishing_destination2_error_mapper: Final[
    ErrorMapper[CreatePublishingDestination2ErrorBody]
] = _CreatePublishingDestination2Error()
