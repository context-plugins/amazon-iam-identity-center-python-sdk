from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

PutApplicationSessionConfigurationErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _PutApplicationSessionConfigurationError:
    def map(self, status_code: int, content: bytes) -> PutApplicationSessionConfigurationErrorBody:
        match status_code:
            case 400 | 403 | 404 | 409 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


put_application_session_configuration_error_mapper: Final[
    ErrorMapper[PutApplicationSessionConfigurationErrorBody]
] = _PutApplicationSessionConfigurationError()
