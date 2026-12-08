from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ListAccountAssignmentDeletionStatusErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ListAccountAssignmentDeletionStatusError:
    def map(self, status_code: int, content: bytes) -> ListAccountAssignmentDeletionStatusErrorBody:
        match status_code:
            case 400 | 403 | 404 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


list_account_assignment_deletion_status_error_mapper: Final[
    ErrorMapper[ListAccountAssignmentDeletionStatusErrorBody]
] = _ListAccountAssignmentDeletionStatusError()
