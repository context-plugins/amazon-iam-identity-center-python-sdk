from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GetApplicationSessionConfigurationErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GetApplicationSessionConfigurationError:
    def map(self, status_code: int, content: bytes) -> GetApplicationSessionConfigurationErrorBody:
        match status_code:
            case 400 | 403 | 404 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_application_session_configuration_error_mapper: Final[
    ErrorMapper[GetApplicationSessionConfigurationErrorBody]
] = _GetApplicationSessionConfigurationError()
