from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ListApplicationAccessScopesErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ListApplicationAccessScopesError:
    def map(self, status_code: int, content: bytes) -> ListApplicationAccessScopesErrorBody:
        match status_code:
            case 400 | 403 | 404 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


list_application_access_scopes_error_mapper: Final[
    ErrorMapper[ListApplicationAccessScopesErrorBody]
] = _ListApplicationAccessScopesError()
