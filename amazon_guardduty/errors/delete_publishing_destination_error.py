from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.bad_request_exception import BadRequestException
from ..models.internal_server_error_exception import InternalServerErrorException

DeletePublishingDestinationErrorBody: TypeAlias = BadRequestException | InternalServerErrorException | RawError


@dataclass(frozen=True, slots=True)
class _DeletePublishingDestinationError:
    def map(self, status_code: int, content: bytes) -> DeletePublishingDestinationErrorBody:
        match status_code:
            case 400:
                return decode_json[BadRequestException](content)
            case 500:
                return decode_json[InternalServerErrorException](content)
            case _:
                return RawError(status_code, content)


delete_publishing_destination_error_mapper: Final[
    ErrorMapper[DeletePublishingDestinationErrorBody]
] = _DeletePublishingDestinationError()
