from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.invalid_client_metadata_exception import InvalidClientMetadataException
from ..models.oidc_internal_server_exception import OidcInternalServerException

RegisterClientErrorBody: TypeAlias = InvalidClientMetadataException | OidcInternalServerException | RawError


@dataclass(frozen=True, slots=True)
class _RegisterClientError:
    def map(self, status_code: int, content: bytes) -> RegisterClientErrorBody:
        match status_code:
            case 400:
                return decode_json[InvalidClientMetadataException](content)
            case 500:
                return decode_json[OidcInternalServerException](content)
            case _:
                return RawError(status_code, content)


register_client_error_mapper: Final[ErrorMapper[RegisterClientErrorBody]] = _RegisterClientError()
