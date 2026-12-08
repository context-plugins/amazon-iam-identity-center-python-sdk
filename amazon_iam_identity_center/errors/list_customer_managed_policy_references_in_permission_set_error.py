from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ListCustomerManagedPolicyReferencesInPermissionSetErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ListCustomerManagedPolicyReferencesInPermissionSetError:
    def map(self, status_code: int, content: bytes) -> ListCustomerManagedPolicyReferencesInPermissionSetErrorBody:
        match status_code:
            case 400 | 403 | 404 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


list_customer_managed_policy_references_in_permission_set_error_mapper: Final[
    ErrorMapper[ListCustomerManagedPolicyReferencesInPermissionSetErrorBody]
] = _ListCustomerManagedPolicyReferencesInPermissionSetError()
