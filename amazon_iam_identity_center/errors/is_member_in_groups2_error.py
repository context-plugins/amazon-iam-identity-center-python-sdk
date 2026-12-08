from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

IsMemberInGroups2ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _IsMemberInGroups2Error:
    def map(self, status_code: int, content: bytes) -> IsMemberInGroups2ErrorBody:
        match status_code:
            case 400 | 403 | 404 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


is_member_in_groups2_error_mapper: Final[ErrorMapper[IsMemberInGroups2ErrorBody]] = _IsMemberInGroups2Error()
