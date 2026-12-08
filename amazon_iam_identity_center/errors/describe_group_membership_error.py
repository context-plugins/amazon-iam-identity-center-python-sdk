from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DescribeGroupMembershipErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DescribeGroupMembershipError:
    def map(self, status_code: int, content: bytes) -> DescribeGroupMembershipErrorBody:
        match status_code:
            case 400 | 403 | 404 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


describe_group_membership_error_mapper: Final[
    ErrorMapper[DescribeGroupMembershipErrorBody]
] = _DescribeGroupMembershipError()
