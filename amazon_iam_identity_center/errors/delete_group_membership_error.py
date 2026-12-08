from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DeleteGroupMembershipErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DeleteGroupMembershipError:
    def map(self, status_code: int, content: bytes) -> DeleteGroupMembershipErrorBody:
        match status_code:
            case 400 | 403 | 404 | 409 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


delete_group_membership_error_mapper: Final[ErrorMapper[DeleteGroupMembershipErrorBody]] = _DeleteGroupMembershipError()
