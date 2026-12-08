from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DescribePermissionSetProvisioningStatusErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DescribePermissionSetProvisioningStatusError:
    def map(self, status_code: int, content: bytes) -> DescribePermissionSetProvisioningStatusErrorBody:
        match status_code:
            case 400 | 403 | 404 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


describe_permission_set_provisioning_status_error_mapper: Final[
    ErrorMapper[DescribePermissionSetProvisioningStatusErrorBody]
] = _DescribePermissionSetProvisioningStatusError()
