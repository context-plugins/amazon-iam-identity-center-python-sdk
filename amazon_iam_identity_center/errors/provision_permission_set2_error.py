from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ProvisionPermissionSet2ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ProvisionPermissionSet2Error:
    def map(self, status_code: int, content: bytes) -> ProvisionPermissionSet2ErrorBody:
        match status_code:
            case 400 | 403 | 404 | 409 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


provision_permission_set2_error_mapper: Final[
    ErrorMapper[ProvisionPermissionSet2ErrorBody]
] = _ProvisionPermissionSet2Error()
