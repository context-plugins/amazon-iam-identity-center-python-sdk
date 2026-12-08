from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DetachCustomerManagedPolicyReferenceFromPermissionSetErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DetachCustomerManagedPolicyReferenceFromPermissionSetError:
    def map(self, status_code: int, content: bytes) -> DetachCustomerManagedPolicyReferenceFromPermissionSetErrorBody:
        match status_code:
            case 400 | 403 | 404 | 409 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


detach_customer_managed_policy_reference_from_permission_set_error_mapper: Final[
    ErrorMapper[DetachCustomerManagedPolicyReferenceFromPermissionSetErrorBody]
] = _DetachCustomerManagedPolicyReferenceFromPermissionSetError()
