from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GetApplicationGrantErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GetApplicationGrantError:
    def map(self, status_code: int, content: bytes) -> GetApplicationGrantErrorBody:
        match status_code:
            case 400 | 403 | 404 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_application_grant_error_mapper: Final[ErrorMapper[GetApplicationGrantErrorBody]] = _GetApplicationGrantError()
