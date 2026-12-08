from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DeleteApplicationGrantErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DeleteApplicationGrantError:
    def map(self, status_code: int, content: bytes) -> DeleteApplicationGrantErrorBody:
        match status_code:
            case 400 | 403 | 404 | 409 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


delete_application_grant_error_mapper: Final[
    ErrorMapper[DeleteApplicationGrantErrorBody]
] = _DeleteApplicationGrantError()
