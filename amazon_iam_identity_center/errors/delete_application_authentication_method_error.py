from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DeleteApplicationAuthenticationMethodErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DeleteApplicationAuthenticationMethodError:
    def map(self, status_code: int, content: bytes) -> DeleteApplicationAuthenticationMethodErrorBody:
        match status_code:
            case 400 | 403 | 404 | 409 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


delete_application_authentication_method_error_mapper: Final[
    ErrorMapper[DeleteApplicationAuthenticationMethodErrorBody]
] = _DeleteApplicationAuthenticationMethodError()
