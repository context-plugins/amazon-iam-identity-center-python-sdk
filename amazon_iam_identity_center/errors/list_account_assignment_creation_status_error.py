from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ListAccountAssignmentCreationStatusErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ListAccountAssignmentCreationStatusError:
    def map(self, status_code: int, content: bytes) -> ListAccountAssignmentCreationStatusErrorBody:
        match status_code:
            case 400 | 403 | 404 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


list_account_assignment_creation_status_error_mapper: Final[
    ErrorMapper[ListAccountAssignmentCreationStatusErrorBody]
] = _ListAccountAssignmentCreationStatusError()
