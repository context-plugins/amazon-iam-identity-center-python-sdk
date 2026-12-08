from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ListAccountAssignmentsForPrincipalErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ListAccountAssignmentsForPrincipalError:
    def map(self, status_code: int, content: bytes) -> ListAccountAssignmentsForPrincipalErrorBody:
        match status_code:
            case 400 | 403 | 404 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


list_account_assignments_for_principal_error_mapper: Final[
    ErrorMapper[ListAccountAssignmentsForPrincipalErrorBody]
] = _ListAccountAssignmentsForPrincipalError()
