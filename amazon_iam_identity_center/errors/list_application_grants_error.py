from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ListApplicationGrantsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ListApplicationGrantsError:
    def map(self, status_code: int, content: bytes) -> ListApplicationGrantsErrorBody:
        match status_code:
            case 400 | 403 | 404 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


list_application_grants_error_mapper: Final[ErrorMapper[ListApplicationGrantsErrorBody]] = _ListApplicationGrantsError()
