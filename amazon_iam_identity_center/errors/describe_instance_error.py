from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DescribeInstanceErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DescribeInstanceError:
    def map(self, status_code: int, content: bytes) -> DescribeInstanceErrorBody:
        match status_code:
            case 400 | 403 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


describe_instance_error_mapper: Final[ErrorMapper[DescribeInstanceErrorBody]] = _DescribeInstanceError()
