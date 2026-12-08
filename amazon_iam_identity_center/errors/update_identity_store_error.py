from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

UpdateIdentityStoreErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _UpdateIdentityStoreError:
    def map(self, status_code: int, content: bytes) -> UpdateIdentityStoreErrorBody:
        match status_code:
            case 400 | 403 | 404 | 409 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


update_identity_store_error_mapper: Final[ErrorMapper[UpdateIdentityStoreErrorBody]] = _UpdateIdentityStoreError()
