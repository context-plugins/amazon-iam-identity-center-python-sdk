from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

CreateInstanceErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _CreateInstanceError:
    def map(self, status_code: int, content: bytes) -> CreateInstanceErrorBody:
        match status_code:
            case 400 | 402 | 403 | 409 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


create_instance_error_mapper: Final[ErrorMapper[CreateInstanceErrorBody]] = _CreateInstanceError()
