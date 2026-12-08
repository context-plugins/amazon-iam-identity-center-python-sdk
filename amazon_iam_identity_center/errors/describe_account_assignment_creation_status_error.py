from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DescribeAccountAssignmentCreationStatusErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DescribeAccountAssignmentCreationStatusError:
    def map(self, status_code: int, content: bytes) -> DescribeAccountAssignmentCreationStatusErrorBody:
        match status_code:
            case 400 | 403 | 404 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


describe_account_assignment_creation_status_error_mapper: Final[
    ErrorMapper[DescribeAccountAssignmentCreationStatusErrorBody]
] = _DescribeAccountAssignmentCreationStatusError()
