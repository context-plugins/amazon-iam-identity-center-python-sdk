from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DescribeUserErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DescribeUserError:
    def map(self, status_code: int, content: bytes) -> DescribeUserErrorBody:
        match status_code:
            case 400 | 403 | 404 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


describe_user_error_mapper: Final[ErrorMapper[DescribeUserErrorBody]] = _DescribeUserError()
