from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

CreateInstanceAccessControlAttributeConfigurationErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _CreateInstanceAccessControlAttributeConfigurationError:
    def map(self, status_code: int, content: bytes) -> CreateInstanceAccessControlAttributeConfigurationErrorBody:
        match status_code:
            case 400 | 403 | 404 | 409 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


create_instance_access_control_attribute_configuration_error_mapper: Final[
    ErrorMapper[CreateInstanceAccessControlAttributeConfigurationErrorBody]
] = _CreateInstanceAccessControlAttributeConfigurationError()
