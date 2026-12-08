from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.invalid_client_exception import InvalidClientException
from ..models.oidc_internal_server_exception import OidcInternalServerException
from ..models.oidc_invalid_request_exception import OidcInvalidRequestException

StartDeviceAuthorizationErrorBody: TypeAlias = (
    OidcInvalidRequestException | InvalidClientException | OidcInternalServerException | RawError
)


@dataclass(frozen=True, slots=True)
class _StartDeviceAuthorizationError:
    def map(self, status_code: int, content: bytes) -> StartDeviceAuthorizationErrorBody:
        match status_code:
            case 400:
                return decode_json[OidcInvalidRequestException](content)
            case 401:
                return decode_json[InvalidClientException](content)
            case 500:
                return decode_json[OidcInternalServerException](content)
            case _:
                return RawError(status_code, content)


start_device_authorization_error_mapper: Final[
    ErrorMapper[StartDeviceAuthorizationErrorBody]
] = _StartDeviceAuthorizationError()
