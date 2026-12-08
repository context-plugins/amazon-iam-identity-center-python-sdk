from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ListPermissionSetProvisioningStatusErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ListPermissionSetProvisioningStatusError:
    def map(self, status_code: int, content: bytes) -> ListPermissionSetProvisioningStatusErrorBody:
        match status_code:
            case 400 | 403 | 404 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


list_permission_set_provisioning_status_error_mapper: Final[
    ErrorMapper[ListPermissionSetProvisioningStatusErrorBody]
] = _ListPermissionSetProvisioningStatusError()
