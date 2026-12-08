from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ListApplicationProvidersErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ListApplicationProvidersError:
    def map(self, status_code: int, content: bytes) -> ListApplicationProvidersErrorBody:
        match status_code:
            case 400 | 403 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


list_application_providers_error_mapper: Final[
    ErrorMapper[ListApplicationProvidersErrorBody]
] = _ListApplicationProvidersError()
