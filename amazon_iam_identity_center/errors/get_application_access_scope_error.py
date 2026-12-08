from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GetApplicationAccessScopeErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GetApplicationAccessScopeError:
    def map(self, status_code: int, content: bytes) -> GetApplicationAccessScopeErrorBody:
        match status_code:
            case 400 | 403 | 404 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_application_access_scope_error_mapper: Final[
    ErrorMapper[GetApplicationAccessScopeErrorBody]
] = _GetApplicationAccessScopeError()
