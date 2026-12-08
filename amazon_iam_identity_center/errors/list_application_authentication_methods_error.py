from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ListApplicationAuthenticationMethodsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ListApplicationAuthenticationMethodsError:
    def map(self, status_code: int, content: bytes) -> ListApplicationAuthenticationMethodsErrorBody:
        match status_code:
            case 400 | 403 | 404 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


list_application_authentication_methods_error_mapper: Final[
    ErrorMapper[ListApplicationAuthenticationMethodsErrorBody]
] = _ListApplicationAuthenticationMethodsError()
