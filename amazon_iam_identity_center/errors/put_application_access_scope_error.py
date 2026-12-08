from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

PutApplicationAccessScopeErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _PutApplicationAccessScopeError:
    def map(self, status_code: int, content: bytes) -> PutApplicationAccessScopeErrorBody:
        match status_code:
            case 400 | 403 | 404 | 409 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


put_application_access_scope_error_mapper: Final[
    ErrorMapper[PutApplicationAccessScopeErrorBody]
] = _PutApplicationAccessScopeError()
