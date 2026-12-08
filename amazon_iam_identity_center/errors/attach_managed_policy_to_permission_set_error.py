from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

AttachManagedPolicyToPermissionSetErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _AttachManagedPolicyToPermissionSetError:
    def map(self, status_code: int, content: bytes) -> AttachManagedPolicyToPermissionSetErrorBody:
        match status_code:
            case 400 | 402 | 403 | 404 | 409 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


attach_managed_policy_to_permission_set_error_mapper: Final[
    ErrorMapper[AttachManagedPolicyToPermissionSetErrorBody]
] = _AttachManagedPolicyToPermissionSetError()
