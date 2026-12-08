from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GetPermissionsBoundaryForPermissionSetErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GetPermissionsBoundaryForPermissionSetError:
    def map(self, status_code: int, content: bytes) -> GetPermissionsBoundaryForPermissionSetErrorBody:
        match status_code:
            case 400 | 403 | 404 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_permissions_boundary_for_permission_set_error_mapper: Final[
    ErrorMapper[GetPermissionsBoundaryForPermissionSetErrorBody]
] = _GetPermissionsBoundaryForPermissionSetError()
