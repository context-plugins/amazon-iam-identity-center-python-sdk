from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ListIdentityStoresErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ListIdentityStoresError:
    def map(self, status_code: int, content: bytes) -> ListIdentityStoresErrorBody:
        match status_code:
            case 400 | 403 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


list_identity_stores_error_mapper: Final[ErrorMapper[ListIdentityStoresErrorBody]] = _ListIdentityStoresError()
