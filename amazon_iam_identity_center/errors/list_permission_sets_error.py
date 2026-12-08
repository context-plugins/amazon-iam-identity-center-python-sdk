from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ListPermissionSetsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ListPermissionSetsError:
    def map(self, status_code: int, content: bytes) -> ListPermissionSetsErrorBody:
        match status_code:
            case 400 | 403 | 404 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


list_permission_sets_error_mapper: Final[ErrorMapper[ListPermissionSetsErrorBody]] = _ListPermissionSetsError()
