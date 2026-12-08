from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ListInstances2ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ListInstances2Error:
    def map(self, status_code: int, content: bytes) -> ListInstances2ErrorBody:
        match status_code:
            case 400 | 403 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


list_instances2_error_mapper: Final[ErrorMapper[ListInstances2ErrorBody]] = _ListInstances2Error()
