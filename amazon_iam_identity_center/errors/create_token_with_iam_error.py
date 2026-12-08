from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.invalid_client_exception import InvalidClientException
from ..models.oidc_access_denied_exception import OidcAccessDeniedException
from ..models.oidc_internal_server_exception import OidcInternalServerException

CreateTokenWithIamErrorBody: TypeAlias = (
    OidcAccessDeniedException | InvalidClientException | OidcInternalServerException | RawError
)


@dataclass(frozen=True, slots=True)
class _CreateTokenWithIamError:
    def map(self, status_code: int, content: bytes) -> CreateTokenWithIamErrorBody:
        match status_code:
            case 400:
                return decode_json[OidcAccessDeniedException](content)
            case 401:
                return decode_json[InvalidClientException](content)
            case 500:
                return decode_json[OidcInternalServerException](content)
            case _:
                return RawError(status_code, content)


create_token_with_iam_error_mapper: Final[ErrorMapper[CreateTokenWithIamErrorBody]] = _CreateTokenWithIamError()
