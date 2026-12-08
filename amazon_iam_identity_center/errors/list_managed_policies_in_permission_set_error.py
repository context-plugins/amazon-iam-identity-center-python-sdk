from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ListManagedPoliciesInPermissionSetErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ListManagedPoliciesInPermissionSetError:
    def map(self, status_code: int, content: bytes) -> ListManagedPoliciesInPermissionSetErrorBody:
        match status_code:
            case 400 | 403 | 404 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


list_managed_policies_in_permission_set_error_mapper: Final[
    ErrorMapper[ListManagedPoliciesInPermissionSetErrorBody]
] = _ListManagedPoliciesInPermissionSetError()
