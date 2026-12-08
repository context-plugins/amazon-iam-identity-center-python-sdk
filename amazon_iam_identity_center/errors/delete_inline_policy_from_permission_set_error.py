from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DeleteInlinePolicyFromPermissionSetErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DeleteInlinePolicyFromPermissionSetError:
    def map(self, status_code: int, content: bytes) -> DeleteInlinePolicyFromPermissionSetErrorBody:
        match status_code:
            case 400 | 403 | 404 | 409 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


delete_inline_policy_from_permission_set_error_mapper: Final[
    ErrorMapper[DeleteInlinePolicyFromPermissionSetErrorBody]
] = _DeleteInlinePolicyFromPermissionSetError()
