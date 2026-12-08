from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

AttachCustomerManagedPolicyReferenceToPermissionSetErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _AttachCustomerManagedPolicyReferenceToPermissionSetError:
    def map(self, status_code: int, content: bytes) -> AttachCustomerManagedPolicyReferenceToPermissionSetErrorBody:
        match status_code:
            case 400 | 402 | 403 | 404 | 409 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


attach_customer_managed_policy_reference_to_permission_set_error_mapper: Final[
    ErrorMapper[AttachCustomerManagedPolicyReferenceToPermissionSetErrorBody]
] = _AttachCustomerManagedPolicyReferenceToPermissionSetError()
