from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.invalid_request_exception import InvalidRequestException
from ..models.resource_not_found_exception import ResourceNotFoundException
from ..models.too_many_requests_exception import TooManyRequestsException
from ..models.unauthorized_exception import UnauthorizedException

ListAccountRolesErrorBody: TypeAlias = (
    InvalidRequestException | UnauthorizedException | ResourceNotFoundException | TooManyRequestsException | RawError
)


@dataclass(frozen=True, slots=True)
class _ListAccountRolesError:
    def map(self, status_code: int, content: bytes) -> ListAccountRolesErrorBody:
        match status_code:
            case 400:
                return decode_json[InvalidRequestException](content)
            case 401:
                return decode_json[UnauthorizedException](content)
            case 404:
                return decode_json[ResourceNotFoundException](content)
            case 429:
                return decode_json[TooManyRequestsException](content)
            case _:
                return RawError(status_code, content)


list_account_roles_error_mapper: Final[ErrorMapper[ListAccountRolesErrorBody]] = _ListAccountRolesError()
